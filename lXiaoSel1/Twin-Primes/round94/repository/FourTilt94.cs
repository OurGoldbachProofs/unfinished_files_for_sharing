// R94r. Fourth increment in T_.265; units 1/(16R) and 1e-16.
using System;
using System.Runtime.CompilerServices;
public static class FourTilt94 {
 const int K=512,N=4*K;
 const long Q=100000000000L;
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static int T(int R,int t){return Math.Min(R+t,2*R-3*t);}
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static int H(int R,int t,int n){return Math.Min(5*R/4,Math.Min(R+t+n,2*R-3*t));}
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static int L(int R,int t,int n){return Math.Min(R+t,2*R-3*(t+n));}
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static int P(int R,int t,int n,int shift){
    return 4*t<R && 4*(t+n)>R? 5*R/4:T(R,t+shift);
 }
 static int Corners(int R,int u,int v,int w,bool conditional){
   int r=0;
   for(int i=0;i<=1;i++)for(int j=0;j<=1;j++)for(int k=0;k<=1;k++){
     int b=Math.Max(8*R/7,P(R,u,1,i));
     b=Math.Max(b,Math.Max(P(R,u+v,2,i+j),P(R,u+w,2,i+k)));
     if(conditional)b=Math.Max(b,P(R,v+w,2,j+k));
     r+=b;
   }
   return r;
 }
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static void Offer(int R,int t,int n,int g,ref int a,ref int b){
    int x=T(R,t),y=T(R,t+n);
    if(2*(t+n+g)<Math.Min(x,y)&& x+y>a+b){a=x;b=y;}
 }
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static long Pay(int h,int i,int end,int[] c,long[] pre,long unit){
   int j=Math.Min(N,Math.Max(i,(K*end-1)/(16*h)-2*K));
   return pre[j]-pre[i]+c[j]*((unit+end-1)/end);
 }
 const long CS=1000000000L;
 static long[] Tax(int R, int m){
   var arr=new long[R+5];for(long i=1;i<=R+4;i++)arr[i]=1+(CS-1)/(m*i*(i+1));
   return arr;
 }
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static long Mid(long credit,long net,long tax,long den,int sh) {
   long value=net-tax*((credit-net)/CS+1);
   if(value<=0)return 0;
   long rem;long body=Math.DivRem(value,den,out rem);
   return (body<<sh)+(rem<<sh)/den;
 }
 public static void Run(int R,string amounts){
   int[] c=Array.ConvertAll(amounts.Split(','),int.Parse);
   if(c.Length!=N+1 || R%1400!=0 || R<1400 || R>4200|| c[N]!=0||c[0]>200000)throw new Exception();
   long unit=32L*R*Q,total=0,count=0,nz=0;
   var pre=new long[R/7+2][];
   for(int h=R/56;h<=R/7+1;h++){
     var row=pre[h]=new long[N+1];
     for(int i=0;i<N;i++){
       int den=16*h*(2*K+i+1);
       row[i+1]=row[i]+(c[i]-c[i+1])*((unit*K+den-1)/den);
     }
   }
   var tax=Tax(R,11);var extra=Tax(R,5);
   for(int u=R/14;u<53*R/200;u++){
    int U=u+1,b0=Math.Max(8*R/7,L(R,u,1)),B0=Math.Max(8*R/7,H(R,u,1));
    for(int v=R/22;v<u&&2*U+6*(v+1)<b0;v++){
     int V=v+1,b2=Math.Max(b0,L(R,u+v,2)),B2=Math.Max(B0,H(R,u+v,2));
     for(int w=R/35;w<v;w++){
       int W=w+1,s=u+v+w;
       int l=L(R,v+w,2),r=H(R,v+w,2);
       bool maybe=4*u+2*(v+w)<r;
       int b=Math.Max(Math.Max(b2,L(R,u+w,2)),4*U+2*(V+W)<l?l:0);
       int B=Math.Max(Math.Max(B2,H(R,u+w,2)),maybe?r:0);
       int low=Math.Max(R/56,(b-2*s-20)/14);
       int high=Math.Min(w,(5*R/4-2*s+5)/6);
       if(low>=high||b>=5*R/4)continue;
       int bar=Corners(R,u,v,w,maybe);
       long den=(long)U*V*W,den2=2L*(2*u+1)*(2*v+1)*(2*w+1);
       long fee=tax[u]+tax[v]+tax[w];
       for(int h=low;h<high;h++){
         int H1=h+1, S=s+h, x=0,y=0;
         Offer(R,u+h,2,Math.Max(2*V,V+2*W),ref x,ref y);
         Offer(R,v+w+h,3,2*U,ref x,ref y);
         Offer(R,u+w+h,3,2*V,ref x,ref y);
         Offer(R,u+v+h,3,2*W,ref x,ref y);
         if(x+y<=2*b || x+y<=4*(S+2)+4*(2*h+1))continue;
         int A;
         if(b-2*(S+4)>=4*H1)A=bar-16*(S+2);
         else if(B-2*S<=4*h)A=16*(2*h+1);
         else A=4*(Math.Max(B-2*(S+4),4*H1)+Math.Max(B-2*S,4*h));
         int e=8*x-16*S,f=8*y-16*(S+4);
         if(e+f<=2*A|| A>=48*(2*h+1))continue;
         if(f<16*h || e<f || A<16*(2*h+1))throw new Exception();
         int i=(K*A)/(8*(2*h+1))-2*K;
         long credit=2L*c[i]*(unit/A),value=credit-Pay(h,i,e,c,pre[h],unit)-Pay(H1,i,f,c,pre[H1],unit);
         count++;
         if(value>0){
           long alt=Mid(credit,value,fee+tax[h]+extra[h],den2*(2*h+1),4);
           total=checked(total+Math.Max(alt,value/(2L*den*H1)));
           nz++;
         }
       }
     }
    }
   }
   Console.WriteLine(R+" "+count+" "+nz+" "+total);
 }
}
