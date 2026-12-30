"""Bearbeitet eine vorhandene trockene Aufnahme. Benötigt numpy, scipy und soundfile."""
from pathlib import Path
import argparse
import numpy as np
import soundfile as sf
from scipy import signal

def effekt(x,r,rolle):
    if rolle == "Torwaerter":
        x=signal.resample_poly(x,106,100,axis=0)
        x=x/np.max(abs(x))
        t=np.arange(len(x))[:,None]/r
        y=signal.sosfilt(signal.butter(2,[120,1800],fs=r,btype='bandpass',output='sos'),x,axis=0)
        return .81*x+.14*np.tanh(3*y)+.072*y*np.sin(t*2*np.pi*47+np.sin(t*17))
    if rolle not in ("Theobald","Alien"):
        return x
    x=signal.sosfilt(signal.butter(2,95,fs=r,btype='highpass',output='sos'),x.mean(1))
    if rolle=='Alien':
        time=np.arange(len(x))/r
        # Die Kontur der Referenz auf die Dauer der neuen Zeile übertragen.
        rate=np.interp(time*6.7/(len(x)/r),[0,.25,.58,1.05,1.43,1.77,2.4,2.75,3.55,3.95,4.27,4.65,5.08,5.6,6.35],[1,1.03,1.27,.91,1,1.21,.93,1.35,1.14,.91,1.2,.96,1.12,1.23,.84])
        target=np.cumsum(1/rate)/r
        x=np.interp(np.arange(0,target[-1],1/r),target,x)
    else:
        x=signal.resample_poly(x,106,100)
    x=np.pad(x,(0,round(r*.42)))
    t=np.arange(len(x))/r
    def delay(d):
        return np.interp(t-d,t,x,left=0,right=0)
    if rolle=='Theobald':
        ir=np.random.default_rng(59).standard_normal(int(r*.62))
        ir=signal.sosfilt(signal.butter(2,[500,6100],fs=r,btype='bandpass',output='sos'),ir)
        ir*=np.exp(-np.arange(len(ir))/(r*.128))
        ir/=np.linalg.norm(ir)
        tail=signal.fftconvolve(delay(.044),ir)[:len(t)]
        y=x+.16*tail+.11*delay(.073+.0016*np.sin(t*16))
    else:
        z=signal.hilbert(x)
        ph=2*np.pi*39*t+2.6*np.sin(t*21)
        y=.45*x+.47*(z*np.exp(1j*ph)).real+.23*delay(.011+.0018*np.sin(52*t))+.16*x*np.sin(t*740)
    return np.column_stack([y,y])

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('rolle',choices=['Finn','Oskar','Emma','Lina','Torwaerter','Konrad','Adelheid','Mortimer','Theobald','Alien'])
    a.add_argument('quelle',type=Path)
    a.add_argument('ziel',type=Path)
    args=a.parse_args()
    if args.ziel.exists() or args.ziel.suffix.lower()!='.wav':
        a.error('Bitte einen neuen WAV-Dateinamen wählen.')
    x,r=sf.read(args.quelle,always_2d=True)
    if r!=48000 or len(x)<2400 or np.max(abs(x))<1e-6:
        a.error('Erwartet eine hörbare Aufnahme mit 48 kHz und mindestens 50 ms Länge.')
    y=effekt(x,r,args.rolle)
    y[:480]*=np.linspace(0,1,480)[:,None]
    y[-1200:]*=np.linspace(1,0,1200)[:,None]
    rms=np.sqrt(np.mean(y*y,axis=1))
    rms=np.sqrt(np.mean(rms[rms>rms.max()*.045]**2))
    y*=min(.85/abs(y).max(),.126/rms)
    sf.write(args.ziel,y,r,subtype='PCM_16')
