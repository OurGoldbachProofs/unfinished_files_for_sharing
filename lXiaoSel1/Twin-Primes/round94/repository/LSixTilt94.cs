// R94r. Sixth low in T_.265; units 1/(64R) and 2e-16.
using System;
using System.Runtime.CompilerServices;
public static class LSixTilt94 {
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
 static int Corners(int R,int u,int v,int w,int h,int mask,int[] b4){
   int r=0;
   for(int i=0;i<=1;i++)for(int j=0;j<=1;j++)for(int k=0;k<=1;k++)for(int l=0;l<=1;l++){
     int b=Math.Max(8*R/7,P(R,u,1,i));
     b=Math.Max(b,Math.Max(P(R,u+v,2,i+j),P(R,u+w,2,i+k)));
     if((mask&1)!=0)b=Math.Max(b,P(R,v+w,2,j+k));
     if((mask&2)!=0)b=Math.Max(b,P(R,u+h,2,i+l));
     if((mask&4)!=0)b=Math.Max(b,P(R,v+w+h,3,j+k+l));
     if((mask&8)!=0)b=Math.Max(b,P(R,u+w+h,3,i+k+l));
     if((mask&16)!=0)b=Math.Max(b,P(R,u+v+h,3,i+j+l));
     r+=b;b4[i+2*j+4*k+8*l]=b-2*(i+j+k+l);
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
 static int Bound(int t,int g,int n,int R,out int slope) {
   if(2*(t+g)>=H(R,t,n)){slope=0;return 0;}
   if(4*(t+n)<=R){slope=1;return R+t;}
   if(4*t>=R){slope=-3;return 2*R-3*t;}
   slope=0;return 5*R/4;
 }
 static int Hinge(int[] a,int t) {
   int n=0;
   for(int i=0;i<32;i++)n+=Math.Max(0,a[i]-t);
   return n;
 }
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
   if(c.Length!=N+1 || R%140!=0 || R<420 || R>1400|| c[N]!=0||c[0]>=200000)throw new Exception();
   long unit=128L*R*Q,total=0,count=0,nz=0;
   var pre=new long[R/10+1][];
   for(int y=R/100;y<=R/10;y++){
     var row=pre[y]=new long[N+1];
     for(int i=0;i<N;i++){
       int den=64*y*(2*K+i+1);
       row[i+1]=row[i]+(c[i]-c[i+1])*((unit*K+den-1)/den);
     }
   }
   var tax=Tax(R,11);var extra=Tax(R,5);
   int[] b4vals=new int[16],d5=new int[32];
   for(int u=R*10/100;u<R/5;u++){
    int U=u+1,b0=Math.Max(8*R/7,L(R,u,1));
    for(int v=R*7/100;v<u&&2*U+6*(v+1)<b0;v++){
     int V=v+1,b2=Math.Max(b0,L(R,u+v,2));
     for(int w=R/20;w<v;w++){
       int W=w+1,s=u+v+w;
       int b=Math.Max(Math.Max(b2,L(R,u+w,2)),Fit(V+W,2*U,L(R,v+w,2)));
       int m=2*(v+w+2*u)<H(R,v+w,2)?1:0;
       int low=Math.Max(R*3/100,(b-2*s-26)/20);
       int high=Math.Min(R/10,Math.Min(w,(5*R/4-2*s+5)/6));
       for(int h=low;h<high;h++){
         int h1=h+1, S=s+h;
         int b4=Math.Max(b0,Math.Max(Fit(U+h1,Math.Max(2*V,V+2*W),L(R,u+h,2)),Fit(V+W+h1,2*U,L(R,v+w+h,3))));
         b4=Math.Max(b4,Math.Max(Fit(U+W+h1,2*V,L(R,u+w+h,3)),Fit(U+V+h1,2*W,L(R,u+v+h,3))));
         if(b4<=2*(S+4+2*h1)||b4>=5*R/4)continue;
         int mask=m;
         if(2*(u+h+Math.Max(2*v,v+2*w))<H(R,u+h,2))mask|=2;
         if(2*(v+w+h+2*u)<H(R,v+w+h,3))mask|=4;
         if(2*(u+w+h+2*v)<H(R,u+w+h,3))mask|=8;
         if(2*(u+v+h+2*w)<H(R,u+v+h,3))mask|=16;
         int bar=Corners(R,u,v,w,h,mask,b4vals);
         int start=Math.Max(R/50,(bar-32*S-300)/256);
         if(start>=h||bar>=20*R)continue;
         int gu=Math.Max(2*v,Math.Max(v+2*w,v+w+2*h));
         int gvw=Math.Max(2*u,u+2*h),guh=Math.Max(2*v,v+2*w);
         int gvh=Math.Max(2*u,u+2*w),gwh=Math.Max(2*u,u+2*v);
         long den=(long)U*V*W*h1;
         for(int z=start;z<h;z++) {
           int J=S+z,Z=z+1;
           int du,dv,dr,dt,ds;
           int a1=Bound(u+z,gu,2,R,out du),a2=Bound(v+w+z,gvw,3,R,out dv),a3=Bound(u+h+z,guh,3,R,out dr),
               a4=Bound(v+h+z,gvh,3,R,out dt),a5=Bound(w+h+z,gwh,3,R,out ds);
           if(Math.Max(a1,Math.Max(Math.Max(a2,a3),Math.Max(a4,a5)))>=5*R/4 && 
                ((du==0&&a1>0)||(dv==0&&a2>0)||(dr==0&&a3>0)||(dt==0&&a4>0)||(ds==0&&a5>0)))continue;
           int ep=0,min=3*R,max=0;
           for(int k=0;k<16;k++) {
             int i=k&1,j=(k>>1)&1,l=(k>>2)&1,o=k>>3;
             int sh=2*(i+j+l+o);
             int q1=a1+du*i-sh,q2=a2+dv*(j+l)-sh,q3=a3+dr*(i+o)-sh,q4=a4+dt*(j+o)-sh,q5=a5+ds*(l+o)-sh;
             int g=Math.Max(b4vals[k],Math.Max(q1,Math.Max(Math.Max(q2,q3),Math.Max(q4,q5))));
             int gg=Math.Max(b4vals[k],Math.Max(q1+du,Math.Max(Math.Max(q2+dv,q3+dr),Math.Max(q4+dt,q5+ds))))-2;
             d5[2*k]=g;d5[2*k+1]=gg;
             min=Math.Min(min,gg);max=Math.Max(max,g);ep+=g+gg;
           }
           // ep = sum of 32 corner upper envelope levels minus the index shifts in S5
           if(ep>=40*R-160)continue;
           int yl=Math.Max(R/100,(ep-64*J-224)/448);
           int yu=Math.Min(z,(5*R/4-2*J+5)/6);
           long dd=2L*den*Z,dd2=2L*(2*u+1)*(2*v+1)*(2*w+1)*(2*h+1)*(2*z+1);
           long fee=tax[u]+tax[v]+tax[w]+tax[h]+tax[z];
           int gu6=Math.Max(Math.Max(2*V,V+2*W),Math.Max(V+W+2*h1,V+W+h1+2*Z));
           int gvw6=Math.Max(2*U,Math.Max(U+2*h1,U+h1+2*Z));
           int guh6=Math.Max(2*V,Math.Max(V+2*W,V+W+2*Z));
           int guz6=Math.Max(2*V,Math.Max(V+2*W,V+W+2*h1));
           for(int y=yl;y<yu;y++){
             int x=0,d=0;
             Offer(R,u+y,2,gu6,ref x,ref d);
             Offer(R,v+w+y,3,gvw6,ref x,ref d);
             Offer(R,u+h+y,3,guh6,ref x,ref d);
             Offer(R,u+z+y,3,guz6,ref x,ref d);
             if(16*(x+d)<=ep+160)continue;
             int Y=y+1,s6=J+y,t=2*s6+4*y,e=32*x-64*s6,f=32*d-64*(s6+6);
             if(f<64*y)continue;
             int A;
             if(t+6<=min)A=ep-64*s6-32;
             else if(t>=max)A=64*(2*y+1);
             else A=64*(2*y+1)+(Hinge(d5,t)+Hinge(d5,t+6)+1)/2;
             if(e+f<=2*A)continue;
             int i=K*A/(32*(2*y+1))-2*K;
             if(i>=N)continue;
             if(i<0 || e<f)throw new Exception();
             long credit=2L*c[i]*(unit/A),value=credit-Pay(y,i,e,c,pre[y],unit)-Pay(Y,i,f,c,pre[Y],unit);
             count++;
             if(value>0){
               long alt=Mid(credit,value,fee+tax[y]+extra[y],dd2*(2*y+1),6);
               total=checked(total+Math.Max(alt,value/(dd*Y)));
               nz++;
             }
           }
         }
       }
     }
    }
   }
   Console.WriteLine(R+" "+count+" "+nz+" "+total);
 }
}
