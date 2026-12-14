// R94r. Fifth high in T_.265; units 1/(8R) and 1e-16.
using System;
using System.Runtime.CompilerServices;
public static class HFiveTilt94 {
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
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static long Pay(int z,int i,int end,int[] c,long[] pre,long unit){
   int j=Math.Min(N+1,Math.Max(i,(K*end-1)/(8*z)-3*K+1));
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
   if(c.Length!=N+2 || R%1400!=0 || R<1400 || R>8400|| c[N+1]!=0||c[0]!=100000)throw new Exception();
   long unit=16L*R*Q,total=0,count=0,nz=0,cells=0;
   var pre=new long[R/10+1][];
   for(int z=R/80;z<=R/10;z++){
     var row=pre[z]=new long[N+2];
     for(int i=0;i<=N;i++){
       int den=8*z*(3*K+i);
       row[i+1]=row[i]+(c[i]-c[i+1])*((unit*K+den-1)/den);
     }
   }
   const long F=10000000;
   long[] ps=new long[R+1];
   for(int i=1;i<=R;i++)ps[i]=ps[i-1]+F/i;
   var tax=Tax(R,11);var extra=Tax(R,5);
   long[] pt=new long[R+1];for(int i=1;i<=R;i++)pt[i]=pt[i-1]+2*F/(2*i-1);
   for(int u=R/5;u<R/4;u++){
     int U=u+1,b0=R+u;
     int vmax=(b0-2*U-1)/6-1;
     for(int h=Math.Max(R/40,R/4-u);h<R/10;h++){
       int h1=h+1,bh=2*R-3*(u+h);
       int bar=Math.Max(b0,bh)+Math.Max(b0+1,bh-3)+Math.Max(b0,bh-3)+Math.Max(b0+1,bh-6);
       int A4=(bh-7)/2-u-h-2;
       int m4=(Math.Max(b0,bh-6)-1)/2-u-3*h-6;
       for(int z=Math.Max(R/80,R-4*u-3*h-4);z<h;z++){
          int Z=z+1;
          int x=T(R,u+z),y=T(R,u+z+2);
          if(2*(x+y)<=bar)continue;
          int D=Math.Min(x,y);
          int A5=(D-1)/2-U-Z;
          int m0=Math.Max(2*h+3,(bar-8*(u+h+8*z)-48)/8+1);
          int m1=Math.Min(m4,Math.Min(2*vmax-1,A5-2*h-4));
          if(m0>m1)continue;
          long den=2L*U*h1*Z,den2=2L*(2*u+1)*(2*h+1)*(2*z+1);
          long fee=tax[u]+3*tax[h]+tax[z]+extra[z];
          for(int m=m0;m<=m1;m++){
             int g=2*(u+m+3*h+6)<b0?A5:Math.Min(A4,A5);
             int lo=Math.Max(m/2+1,2*m+3-g);
             int hi=Math.Min(Math.Min(vmax,m-h-1),g/2-1);
             if(lo>hi)continue;
             int S=u+h+m+z,A=bar-8*S-20,e=4*x-8*S,f=4*y-8*(S+5);
             if(f<4*z)continue;
             if(A<4*(2*z+1)||e<f||e+f<=2*A)throw new Exception();
             int i=Math.Max(0,K*A/(4*(2*z+1))-3*K+1);
             if(i>N)continue;
             long credit=2L*c[i]*(unit/A),value=credit-Pay(z,i,e,c,pre[z],unit)-Pay(Z,i,f,c,pre[Z],unit);
             count++;cells+=hi-lo+1;
             long weight=(ps[hi+1]-ps[lo]+ps[m-lo+1]-ps[m-hi])/(m+2);
             if(value>0){
               long w2=(pt[hi+1]-pt[lo]+pt[m-lo+1]-pt[m-hi])/(m+1);
               long alt=Mid(credit,value,fee,den2,3);
               total=checked(total+Math.Max(alt*w2,(value/den)*weight)/F);
               nz++;
             }
          }
       }
     }
   }
   Console.WriteLine(R+" "+count+" "+nz+" "+cells+" "+total);
 }
}
