// R93r-D. Additional fourth charge; level unit 1/(2R), slope unit 1e-5, money unit 1e-15.
using System;
public static class Missing93 {
 const int K=512,N=4*K;
 const long Q=10000000000L,W=100000000L;
 // lower 10^8 log((b-a)/a) when b>2a:
 static long Lower(int a,int b) {
   long y=W*(b-2*a)/b;
   long z=y*y/W,c=y,l=y;
   for(int i=3;i<31;i+=2){c=c*z/W;l+=c/i;}
   return 2*l;
 }
 static int Theta(int R,int t,int n){return Math.Min(R+t,2*R-3*(t+n));}
 public static void Run(int R,string amounts){
   int[] c=Array.ConvertAll(amounts.Split(','),int.Parse);
   if(c.Length!=N+1||R%1400!=0||R<2800||R>28000||c[N]!=0||c[0]>200000)throw new Exception();
   long Q0=4L*R*Q,unit=Q0*K,tot=0,cnt=0,ctfull=0;
   int h0=R/28;
   var prefix=new long[R/12+1][];
   for(int h=h0;h<=R/12;h++){
     var pr=prefix[h]=new long[N+1];
     for(int i=0;i<N;i++){
       int den=2*h*(2*K+i+1);
       pr[i+1]=pr[i]+(c[i]-c[i+1])*((unit+den-1)/den);
     }
   }
   for(int w=h0+1;w<R/8;w++){
     for(int z=2*(w+1)+1;z+h0+2<=R/4;z++){
       int t=z+w, det=Theta(R,t,2);
       long partial=0;
       for(int h=h0;h<w&&z+h+2<=R/4;h++){
         int B=Math.Max(8*R/7,R+z+h+2), S=t+h;
         int all=Theta(R,S,3),D=Math.Max(det,all);
         if(D<=B||4*(h+1)+2*(S+3)>=8*R/7)continue;
         int b=B-2*S,d=D-2*S;
         if(b>=12*h)continue;
         int i=K*b/(2*h)-2*K,j=Math.Min(N,(K*d-1)/(2*h)-2*K);
         long[] pr=prefix[h];
         long p=c[i]*(Q0/b)+pr[i]-pr[j]-c[j]*((Q0+d-1)/d);
         if(p>0){
           partial=checked(partial+p/(h+1)); cnt++;
           if(all>det)ctfull++;
         }
       }
       if(partial>0){
          long l=Lower(w+1,z);
          long val=checked((partial/W)*l+((partial%W)*l)/W);
          tot=checked(tot+val/((long)(w+1)*(z+1)));
       }
     }
   }
   Console.WriteLine(R+" "+cnt+" "+ctfull+" "+tot);
 }
}
