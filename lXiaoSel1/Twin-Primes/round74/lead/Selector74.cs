// R74. Input-axis third-level upper charge, right slopes from 2 to 5.
using System;
public class Selector74 {
 const int K=128;
 const long Q=100000000000L;
 static int[] c;
 static int D(int u,int v){return Math.Min(4*R+6*u,10*(R-v));}
 static int Th(int u,int v){return Math.Min(5*(R+u),10*R-15*v);}
 static int Fit(int v,int w,int a,int b){return w<a ? 25*R/4-10*(b-v) : 0;}
 static int R;

 static long Cost(int r,int start,int end,long[] pre){
    if(end<=start||start>=50*r)return 0;
    int i=K*start/(10*r)-2*K;
    int j=Math.Min(3*K,(K*end-1)/(10*r)-2*K);
    long unit=20L*R*Q;
    return c[i]*(unit/start)+pre[i]-pre[j]-c[j]*((unit+end-1)/end);
 }
 // Level units 1/(10 R), slope units 1/10000
 public static void Check(int mesh,int low,int high,int step,string amounts){
   if(mesh%1000!=0||mesh<1000||mesh>12000||step<1||(high-low)%step!=0||low<265||high>333)throw new Exception();
   c=Array.ConvertAll(amounts.Split(','),int.Parse);
   if(c.Length!=3*K+1 || c[3*K]!=0 || c[0]>20000)throw new Exception();
   R=mesh;
   int n=(high-low)/step;
   long[] sum=new long[n];
   long[] pre=new long[3*K+1],next=new long[3*K+1];long unit=20L*K*R*Q;
   for(int r=R/40;r<R/8;r++){
     for(int i=0;i<3*K;i++){
       int upper=(2*K+i+1)*10*r;
       pre[i+1]=pre[i]+(c[i]-c[i+1])*((unit+upper-1)/upper);
       upper+=10*(2*K+i+1);next[i+1]=next[i]+(c[i]-c[i+1])*((unit+upper-1)/upper);
     }
     for(int q=r+1;q<R/5;q++){
       for(int p=q+1;p<R/5;p++){
         int s=p+q+r;
         int B=Math.Max(6*R,Th(p+q+2,p+q)),A=B-10*s;
         int guard=10*(s+3+2*(r+1));
         if(B>=25*R/4||A>=50*r||guard>=25*R/4)continue;
         int old=Math.Max(Th(s,s+3),Math.Max(Th(p+r,p+r+2),Th(q+r,q+r+2)));
         long den=(long)(p+1)*(q+1)*(r+1);
         for(int t=0;t<n;t++){
           int a=(low+t*step)*(R/1000), b=a+step*(R/1000);
           int d=Math.Max(old,Math.Max(D(a+r,b+r+1),Math.Max(D(a+p,b+p+1),D(a+q,b+q+1))));
           d=Math.Max(d,Math.Max(Fit(s,s+3,a,b),Math.Max(Fit(p+q,p+q+2,a,b),Math.Max(Fit(p+r,p+r+2,a,b),Fit(q+r,q+r+2,a,b)))));
           if(d<=B||d<=guard)continue;
           int end=d-10*s;
           long gain;
           if(A>=20*r){
               gain=Cost(r,A,end,pre);
               if(B<guard)gain=Math.Min(gain,Cost(r+1,20*(r+1),end-30,next));
           }else gain=Cost(r+1,20*(r+1),end-30,next);
           if(gain>0)sum[t]=checked(sum[t]+gain/den);
         }
       }
     }
   }
   Console.WriteLine("R="+R+" lower integer gains scale 1e15");
   for(int t=0;t<n;t++) Console.WriteLine((low+t*step)+" "+sum[t]);
 }
}
