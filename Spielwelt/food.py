from math import sin,cos,tau,pi

def forms(tube,q):
    def rod(m,a,b,r,t=1,n=10):
        tube(m,a,b,r,r,t,n)
        for end,other in [(a,b),(b,a)]:
            tube(m,end,tuple(v+(v-u)*.001 for v,u in zip(end,other)),r,.0001,t,n)
    def profile(m,x,z,rows,t=1,n=16,stretch=1):
        for (h,r),(H,R) in zip(rows,rows[1:]):
            if H==h:H+=.0002
            if stretch==1:tube(m,(x,h,z),(x,H,z),r,R,t,n)
            else:
                def p(i,y,w):return x+w*cos(i*tau/n),y,z+stretch*w*sin(i*tau/n)
                for i in range(n):
                    q(m,p(i,h,r),p(i+1,h,r),p(i+1,H,R),p(i,H,R),.06,.08,t,i/n,.1)
    def oval(m,x,y,z,r,h,t=1,stretch=1):
        profile(m,x,z,[(y-h*cos(pi*i/8),max(.0001,r*sin(pi*i/8))) for i in range(9)],t,12,stretch)
    return rod,profile,oval
