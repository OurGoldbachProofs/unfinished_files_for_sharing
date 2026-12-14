// R94r. Sixth high in T_.265; units 1/(64R) and 2e-16.
using System;
using System.Runtime.CompilerServices;
public static class HSixTilt94 {
 const int K=256,N=4*K;
 const long Q=50000000000L;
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
 static int[] A8=new int[13]; // ceil(8 E[x-2(V+W+H+3Y)]_+), uniforms on [0,1]
 static long Pow(int x){return x<=0?0:(long)x*x*x*x*x;}
 static void Setup(){
    for(int x=0;x<=12;x++) {
      long z=Pow(x)-3*Pow(x-2)+3*Pow(x-4)-2*Pow(x-6)+3*Pow(x-8)-3*Pow(x-10)+Pow(x-12);
      A8[x]=(int)((z+719)/720);
    }
    if(A8[12]!=48)throw new Exception();
 }
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static int E(int x){return x>=12?8*(x-6):x<=0?0:A8[x];}
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static long Pay(int y,int i,int end,int[] c,long[] pre,long unit){
   int j=Math.Min(N,Math.Max(i,(K*end-1)/(64*y)-2*K));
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
   if(c.Length!=N+1 || R%280!=0 || R<840 || R>4200|| c[N]!=0||c[0]>=200000)throw new Exception();
   long unit=128L*R*Q,total=0,count=0,nz=0,cells=0;
   var pre=new long[R/10+1][];
   for(int y=R/100;y<=R/10;y++){
     var row=pre[y]=new long[N+1];
     for(int i=0;i<N;i++){
       int den=64*y*(2*K+i+1);
       row[i+1]=row[i]+(c[i]-c[i+1])*((unit*K+den-1)/den);
     }
   }
   Setup();var tax=Tax(R,11);var extra=Tax(R,5);
   const long F=10000000;
   long[] ps=new long[R+1];
   for(int i=1;i<=R;i++)ps[i]=ps[i-1]+F/i;
   long[] pt=new long[R+1];for(int i=1;i<=R;i++)pt[i]=pt[i-1]+2*F/(2*i-1);
   for(int u=R/5;u<R/4;u++){
     int U=u+1,b0=R+u;
     int vmax=(b0-2*U-1)/6-1;
     for(int h=Math.Max(R/40,R/4-u+1);h<R/10;h++){
       int h1=h+1,bh=2*R-3*(u+h);
       int A4=(bh-7)/2-u-h-2;
       int m4=(Math.Max(b0,bh-6)-1)/2-u-3*h-6;
       if(m4<2*h+3)break;
       for(int z=Math.Max(R/60,R/4-u);z<h;z++){
         int Z=z+1, bz=2*R-3*(u+z);
         int t0=Math.Max(b0,bz),t1=Math.Max(b0+1,bz-3)-2;
         int t2=Math.Max(b0,bz-3)-2,t3=Math.Max(b0+1,bz-6)-4;
         int j0=u+h+z;
         for(int y=Math.Max(R/100,R-4*u-3*z-6);y<z;y++){
           int Y=y+1;
           int x=T(R,u+y),d=T(R,u+y+2);
           if(2*(x+d)<=t0+t1+t2+t3+8)continue;
           int D=Math.Min(x,d);
           int A6=(D-1)/2-U-Y;
           int m0=Math.Max(2*h+3,(t0-2*(j0+7*y)-24)/2);
           int m1=Math.Min(m4,Math.Min(2*vmax-1,A6-2-h1-Math.Max(h1,2*Z)));
           m1=Math.Min(m1,(x+d)/4-j0-3*y-3);
           if(m0>m1)continue;
           long den=2L*U*h1*Z*Y,den2=2L*(2*u+1)*(2*h+1)*(2*z+1)*(2*y+1);
           long fee=tax[u]+3*tax[h]+tax[z]+tax[y]+extra[y];
           for(int m=m0;m<=m1;m++){
             int g=2*(u+m+3*h+6)<b0?A6:Math.Min(A4,A6);
             int lo=Math.Max(m/2+1,2*m+3-g);
             int hi=Math.Min(Math.Min(vmax,m-h-1),g/2-1);
             if(lo>hi)continue;
             int S=j0+m+y;
             int a=2*S+4*y, e=32*x-64*S,f=32*d-64*(S+6);
             if(f<64*y)continue;
             int A=64*(2*y+1)+E(t0-a)+E(t1-a)+E(t2-a)+E(t3-a);
             if(e+f<=2*A)continue;
             int i=K*A/(32*(2*y+1))-2*K;
             if(i>=N)continue;
             if(i<0 || e<f)throw new Exception();
             long credit=2L*c[i]*(unit/A),value=credit-Pay(y,i,e,c,pre[y],unit)-Pay(Y,i,f,c,pre[Y],unit);
             count++;cells+=hi-lo+1;
             long weight=(ps[hi+1]-ps[lo]+ps[m-lo+1]-ps[m-hi])/(m+2);
             if(value>0){
               long w2=(pt[hi+1]-pt[lo]+pt[m-lo+1]-pt[m-hi])/(m+1);
               long alt=Mid(credit,value,fee,den2,4);
               total=checked(total+Math.Max(alt*w2,(value/den)*weight)/F);
               nz++;
             }
           }
         }
       }
     }
   }
   Console.WriteLine(R+" "+count+" "+nz+" "+cells+" "+total);
 }
}
