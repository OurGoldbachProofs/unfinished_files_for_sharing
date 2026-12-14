// R76c. Pure integer, fixed slots from Test A. Levels in units 1/(2R).
using System;
public static class MarkedA {
    static int R;
    const int K=128;
    static int Hi(int t,int n){return Math.Min(5*R/4,Math.Min(R+t+n,2*R-3*t));}
    static int Lo(int t,int n,int extra){
        int d=Math.Min(R+t,2*R-3*(t+n));
        return 2*(t+n+extra)<d?d:0;
    }
    static int Hist(int t,int n,int extra){
        int d=Hi(t,n);
        return 2*(t+extra)<d?d:0;
    }
    static int Old(int p,int q,int r,int B){
        return Math.Max(B,Math.Max(Hi(p+q+r,3),
              Math.Max(Hist(p+r,2,2*q),Hist(q+r,2,2*p))));
    }
    static long unit;
    static int[] c;
    static long[][] h;
    static void Init(int mesh,int n,string prices){
        checked {
          R=mesh;
          c=Array.ConvertAll(prices.Split(','),int.Parse);
          int k0=n==3?2*K:3*K;
          long Q=n==3?100000000000L:1000000000000L;
          unit=4L*R*K*Q;
          h=new long[R/8+2][];
          if(R%40!=0||R<400||c[c.Length-1]!=0||c.Length!=(n==3?3*K+1:2*K+2))throw new Exception();
          for(int j=R/60;j<h.Length;j++){
             long[] w=h[j]=new long[c.Length];
             for(int i=0;i<c.Length-1;i++){
                 int d=(i+k0+(n==3?1:0))*2*j;
                 if(c[i]<c[i+1])throw new Exception();
                 w[i+1]=w[i]+(c[i]-c[i+1])*((unit+d-1)/d);
             }
          }
        }
    }
    static long Gain(int j,int old,int end,int k0){
        if(old>=10*j||end<=old||old<=0)return 0;
        int a=K*old, b=K*end;
        int l=Math.Max(0,a/(2*j)-k0);
        int r=Math.Max(0,Math.Min(c.Length-1,(b-1)/(2*j)-k0));
        long[] w=h[j];
        return checked(c[l]*(unit/a)+w[l]-w[r]-c[r]*((unit+b-1)/b));
    }
    public static void Third(int mesh,string prices){
        Init(mesh,3,prices);
        long sum=0, count=0;
        for(int r=R/40;r<R/8;r++)
        for(int q=r+1;q<R/5;q++)
        for(int p=q+1;p<R/5;p++){
            int m=p+q+r;
            int guard=2*(m+2*r+5);
            if(guard>=5*R/4)break;
            int B=Math.Max(6*R/5, Hi(p+q,2)), A=B-2*m;
            if(B>=5*R/4||A>=10*r)continue;
            int D=Math.Max(Lo(m,3,0),
                   Math.Max(Lo(p+r,2,2*q+2),Lo(q+r,2,2*p+2)));
            if(D<=B||D<=guard)continue;
            int e=D-2*m;
            long x;
            if(A>=4*r){
                x=Gain(r,A,e,2*K);
                if(B<guard)x=Math.Min(x,Gain(r+1,4*(r+1),e-6,2*K));
            }else x=Gain(r+1,4*(r+1),e-6,2*K);
            if(x>0){
               long den=(long)(p+1)*(q+1)*(r+1);
               sum=checked(sum+x/den);
               count++;
            }
        }
        Console.WriteLine("Third R="+R+" positive="+count+" numerator="+sum+" denominator=1000000000000000");
    }
    static int Pair(int t,int y,int z){return Lo(t,2,Math.Max(2*y+2,y+2*z+3));}
    public static void Fourth(int mesh,string prices){
        Init(mesh,4,prices);
        long sum=0,count=0;
        for(int r=R/40;r<R/8;r++)
        for(int q=r+1;q<R/5;q++)
        for(int p=q+1;p<R/5;p++){
           int m=p+q+r;
           if(2*(m+2*r+5)>=6*R/5)break;
           int B=Old(p,q,r,Math.Max(6*R/5,Hi(p+q,2)));
           if(B>=5*R/4)continue;
           for(int s=Math.Max(R/60,(B-2*m)/12+1);s<r;s++){
              int t=m+s;
              int d=Math.Max(Lo(t,4,0),Math.Max(Lo(t-p,3,2*p+2),Math.Max(Lo(t-q,3,2*q+2),Lo(t-r,3,2*r+2))));
              d=Math.Max(d,Math.Max(Pair(p+s,q,r),Math.Max(Pair(q+s,p,r),Pair(r+s,p,q))));
              if(d<=B)continue;
              long x=Gain(s,B-2*t,d-2*t,3*K-1);
              if(x>0){
                 long den=(long)(p+1)*(q+1)*(r+1)*(s+1);
                 sum=checked(sum+x/den);
                 count++;
              }
           }
        }
        Console.WriteLine("Fourth R="+R+" positive="+count+" numerator="+sum+" denominator=1000000000000000");
    }

    static int E2(int t,int y,int z){return Hist(t,2,Math.Max(2*y,y+2*z));}
    static int B4(int p,int q,int r,int s,int B){
        int m=p+q+r+s;
        int a=Math.Max(Hi(m,4),Math.Max(Hist(m-p,3,2*p),Math.Max(Hist(m-q,3,2*q),Hist(m-r,3,2*r))));
        return Math.Max(B,Math.Max(a,Math.Max(E2(p+s,q,r),Math.Max(E2(q+s,p,r),E2(r+s,p,q)))));
    }
    static int A2(int t,int x,int y,int z){return Lo(t,2,Math.Max(2*x+2,Math.Max(x+2*y+3,x+y+2*z+4)));}
    static int A3(int n,int y,int z){return Lo(n-y-z,3,Math.Max(2*y+2,y+2*z+3));}
    static int Offer5(int p,int q,int r,int s,int v){
        int t=p+q+r+s+v;
        int a=Math.Max(Lo(t,5,0),Math.Max(Math.Max(Lo(t-p,4,2*p+2),Lo(t-q,4,2*q+2)),
                                    Math.Max(Lo(t-r,4,2*r+2),Lo(t-s,4,2*s+2))));
        int b=Math.Max(Math.Max(A3(t,p,q),A3(t,p,r)),Math.Max(A3(t,p,s),A3(t,q,r)));
        int d=Math.Max(A3(t,q,s),A3(t,r,s));
        int e=Math.Max(Math.Max(A2(p+v,q,r,s),A2(q+v,p,r,s)),Math.Max(A2(r+v,p,q,s),A2(s+v,p,q,r)));
        return Math.Max(Math.Max(a,b),Math.Max(d,e));
    }
    public static void Fifth(int mesh,string prices){
        Init(mesh,3,prices);
        long sum=0,count=0;
        for(int r=R/40;r<R/8;r++)
        for(int q=r+1;q<R/5;q++)
        for(int p=q+1;p<R/5;p++){
           int m=p+q+r;
           if(2*(m+2*r+5)>=6*R/5)break;
           int B=Old(p,q,r,Math.Max(6*R/5,Hi(p+q,2)));
           if(B>=5*R/4)continue;
           for(int s=R/50;s<r;s++){
              int f=B4(p,q,r,s,B);
              if(f>=5*R/4)continue;
              long den=(long)(p+1)*(q+1)*(r+1)*(s+1);
              int g=f-2*(m+s);
              for(int v=Math.Max(R/60,g/12+1);v<s;v++){
                 int j=m+s+v;
                 int guard=2*(j+2*v+7);
                 if(guard>=5*R/4)break;
                 int d=Offer5(p,q,r,s,v);
                 if(d<=f||d<=guard)continue;
                 int a=f-2*j,e=d-2*j;
                 long x;
                 if(a>=4*v){
                    x=Gain(v,a,e,2*K);
                    if(f<guard)x=Math.Min(x,Gain(v+1,4*(v+1),e-10,2*K));
                 }else x=Gain(v+1,4*(v+1),e-10,2*K);
                 if(x>0){sum=checked(sum+x/(den*(v+1)));count++;}
              }
           }
        }
        Console.WriteLine("Fifth R="+R+" positive="+count+" numerator="+sum+" denominator=1000000000000000");
    }
}