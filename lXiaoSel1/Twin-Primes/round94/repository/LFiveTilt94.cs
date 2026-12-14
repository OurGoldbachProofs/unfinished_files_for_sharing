// R94r. Fifth low in T_.265; units 1/(32R) and 1e-16.
using System;
using System.Runtime.CompilerServices;
public static class LFiveTilt94 {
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
 static int Corners(int R,int u,int v,int w,int h,int mask){
   int r=0;
   for(int i=0;i<=1;i++)for(int j=0;j<=1;j++)for(int k=0;k<=1;k++)for(int l=0;l<=1;l++){
     int b=Math.Max(8*R/7,P(R,u,1,i));
     b=Math.Max(b,Math.Max(P(R,u+v,2,i+j),P(R,u+w,2,i+k)));
     if((mask&1)!=0)b=Math.Max(b,P(R,v+w,2,j+k));
     if((mask&2)!=0)b=Math.Max(b,P(R,u+h,2,i+l));
     if((mask&4)!=0)b=Math.Max(b,P(R,v+w+h,3,j+k+l));
     if((mask&8)!=0)b=Math.Max(b,P(R,u+w+h,3,i+k+l));
     if((mask&16)!=0)b=Math.Max(b,P(R,u+v+h,3,i+j+l));
     r+=b;
   }
   return r;
 }
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static int Fit(int t,int g,int D){return 2*(t+g)<D?D:0;}
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static void Offer(int R,int t,int n,int g,ref int a,ref int b){
    int x=T(R,t),y=T(R,t+n);
    if(2*(t+n+g)<Math.Min(x,y)&& x+y>a+b){a=x;b=y;}
 }
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static long Pay(int z,int i,int end,int[] c,long[] pre,long unit){
   int j=Math.Min(N+1,Math.Max(i,(K*end-1)/(32*z)-3*K+1));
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
   if(c.Length!=N+2 || R%560!=0 || R<560 || R>2240|| c[N+1]!=0||c[0]!=100000)throw new Exception();
   long unit=64L*R*Q,total=0,count=0,nz=0;
   var pre=new long[R/10+1][];
   for(int z=R/80;z<=R/10;z++){
     var row=pre[z]=new long[N+2];
     for(int i=0;i<=N;i++){
       int den=32*z*(3*K+i);
       row[i+1]=row[i]+(c[i]-c[i+1])*((unit*K+den-1)/den);
     }
   }
   var tax=Tax(R,11);var extra=Tax(R,5);
   for(int u=R*8/100;u<R/5;u++){
    int U=u+1,b0=Math.Max(8*R/7,L(R,u,1));
    for(int v=R*6/100;v<u&&2*U+6*(v+1)<b0;v++){
     int V=v+1,b2=Math.Max(b0,L(R,u+v,2));
     for(int w=R/25;w<v;w++){
       int W=w+1,s=u+v+w;
       int b=Math.Max(Math.Max(b2,L(R,u+w,2)),Fit(V+W,2*U,L(R,v+w,2)));
       int m=2*(v+w+2*u)<H(R,v+w,2)?1:0;
       int low=Math.Max(R/40,(b-2*s-24)/18);
       int high=Math.Min(R/10,Math.Min(w,(5*R/4-2*s+5)/6));
       for(int h=low;h<high;h++){
         int h1=h+1, S=s+h, x=0,y=0;
         int b4=Math.Max(b0,Math.Max(Fit(U+h1,Math.Max(2*V,V+2*W),L(R,u+h,2)),Fit(V+W+h1,2*U,L(R,v+w+h,3))));
         b4=Math.Max(b4,Math.Max(Fit(U+W+h1,2*V,L(R,u+w+h,3)),Fit(U+V+h1,2*W,L(R,u+v+h,3))));
         if(b4<=2*(S+4+2*h1)||b4>=5*R/4)continue;
         int mask=m;
         if(2*(u+h+Math.Max(2*v,v+2*w))<H(R,u+h,2))mask|=2;
         if(2*(v+w+h+2*u)<H(R,v+w+h,3))mask|=4;
         if(2*(u+w+h+2*v)<H(R,u+w+h,3))mask|=8;
         if(2*(u+v+h+2*w)<H(R,u+v+h,3))mask|=16;
         int bar=Corners(R,u,v,w,h,mask);
         int start=Math.Max(R/80,(bar-32*S-192)/256+1);
         if(start>=h||bar>=20*R)continue;
         int gu=Math.Max(2*V,Math.Max(V+2*W,V+W+2*h1));
         int gvw=Math.Max(2*U,U+2*h1);
         int guh=Math.Max(2*V,V+2*W);
         int gvh=Math.Max(2*U,U+2*W);
         int gwh=Math.Max(2*U,U+2*V);
         long den=(long)U*V*W*h1,den2=2L*(2*u+1)*(2*v+1)*(2*w+1)*(2*h+1);
         long fee=tax[u]+tax[v]+tax[w]+tax[h];
         for(int z=start;z<h;z++) {
           int s5=S+z;
           x=y=0;
           Offer(R,u+z,2,gu,ref x,ref y);
           Offer(R,v+w+z,3,gvw,ref x,ref y);
           Offer(R,u+h+z,3,guh,ref x,ref y);
           Offer(R,v+h+z,3,gvh,ref x,ref y);
           Offer(R,w+h+z,3,gwh,ref x,ref y);
           if(8*(x+y)<=bar)continue;
           int A=bar-32*s5-80, e=16*x-32*s5,f=16*y-32*(s5+5);
           if(f<16*z)continue;
           if(A<16*(2*z+1)||e<f||e+f<=2*A)throw new Exception();
           int i=Math.Max(0,K*A/(16*(2*z+1))-3*K+1);
           if(i>N)continue;
           long credit=2L*c[i]*(unit/A),value=credit-Pay(z,i,e,c,pre[z],unit)-Pay(z+1,i,f,c,pre[z+1],unit);
           count++;
           if(value>0){
             long alt=Mid(credit,value,fee+tax[z]+extra[z],den2*(2*z+1),5);
             total=checked(total+Math.Max(alt,value/(2L*den*(z+1))));
             nz++;
           }
         }
       }
     }
    }
   }
   Console.WriteLine(R+" "+count+" "+nz+" "+total);
 }
}
