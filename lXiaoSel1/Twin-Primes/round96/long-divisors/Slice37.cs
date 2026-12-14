using System;
class Slice37 {
 static int[] b=new int[7], c=new int[7];
 static int M,H,d,Z;
 static double u,v,g,a1,a2,a3,a4,a5,m1,m2,m3;
 static double[] h1,h2,h3;
 static long[] n=new long[201],p=new long[201];
 static void apply(){
   int f=49*M*M,q=0,r=1;
   double w=1,x=1,y=1;
   for(int i=0;i<7;i++){
     int j=b[i],z=7*j+d;
     if(i>0&&b[i-1]==j)q++;else q=1;
     r*=q;c[i]=-12*z;f-=6*z*z;
     w*=h1[j];x*=h2[j];y*=h3[j];
   }
   int k2=0,k3=0,e1=0,e2=0,e3=0;
   for(int i=6;i>0;i--)
    for(int j=i-1;j>=0;j--){
      int l=b[i]+b[j]-H;
      if(l>=0){
        k2++;
        int z=l*7+2*d;
        f-=2*z*z;
        c[i]-=4*z;c[j]-=4*z;
      }else if(l==-1){
        e1++;int z=2*d-7;
        if(z>0){c[i]-=4*z;c[j]-=4*z;}
      }
      for(int k=j-1;k>=0;k--){
        int a=l+b[k];
        if(a>=0){
          k3++;
          int z=a*7+3*d;
          f+=2*z*z;
          c[i]+=4*z;c[j]+=4*z;c[k]+=4*z;
        }else if(a>=-2){
          int z=7*a+3*d;
          if(a==-1)e2++;else e3++;
          if(z>0){c[i]+=4*z;c[j]+=4*z;c[k]+=4*z;}
        }else break;
      }
    }
   double mean=f/49.0+v*(-42+(k3*4-k2*10/3.0))+2*(e2*m2+e3*m3-e1*m1);
   int t=0;long y0=0;
   for(int i=0;i<7;i++){t+=c[i];y0+=c[i]*c[i];}
   double sl=Math.Sqrt((7*y0-t*(long)t)*v/294);
   double sd=sl+a1+k2*a2+k3*a3+e1*a4+(e2+e3)*a5;
   w=w*(1+1e-12);
   x=x*(1+1e-12);
   y=y*(1+1e-12);
   double rad=Math.Sqrt((mean*mean+sd*sd)*y);
   double cov=sd*Math.Sqrt(y-1);
   double bound=((mean>=0?x:1)*mean+cov+rad)/2+1e-5;
   double sc=g*4.0/M/r*w;
   int z0=b[0]; n[z0]++;
   if(!(bound>0.0))throw new ArithmeticException();
   p[z0]=checked(p[z0]+(long)(bound*sc*1.00000001e18)+1);
 }
 static void go(int i,int m,int a){
   if(i==6){
     if(m>=a&&m+b[3]<H){b[i]=m;apply();}
     return;
   }
   for(int j=a;j*(7-i)<=m;j++){
     if(i>=3&&m-j>(6-i)*(H-1-(i==3?j:b[3])))continue;
     b[i]=j;go(i+1,m-j,j);
   }
 }
 public static void Main(string[] args){
 M=int.Parse(args[0]);H=M/2;Z=int.Parse(args[1]);
 h1=new double[M];h2=new double[M];h3=new double[M];
 for(d=1;d<=6;d++){
   double[] h=Array.ConvertAll(Console.ReadLine().Split(),x=>BitConverter.Int64BitsToDouble(long.Parse(x)));
   g=h[0];v=h[1];u=d/7.0;
   m1=h[5];m2=h[6];m3=h[7];
   a1=h[2];a2=h[3];a3=h[4];a4=h[8];a5=h[9];
   for(int j=1;j<M;j++){
     h1[j]=1/(j+u);
     h2[j]=1+v/(j*(j+u));
     h3[j]=1+v*(3*j+u)/(j*j*(j+u));
   }
   go(0,M-d,Z);
 }
 long v0=0,total=0;
 for(int z=M/7;z>=Z;z--){
   v0+=n[z];total=checked(total+p[z]);
   if(z<=6)Console.WriteLine("{0} {1} {2} {3}",M,z,v0,total);
 }
 }
}