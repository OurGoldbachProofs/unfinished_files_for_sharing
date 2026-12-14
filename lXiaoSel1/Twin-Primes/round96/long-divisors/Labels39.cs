using System;
using System.IO;
class Labels39 {
 const int S=4000;
 const long Q=1000000000000;
 static int i,V,R,j,M,C,maxk;
 static int[] b=new int[8],a=new int[8];
 static long[,] prev,tab;
 static long[][] lo={new long[4*S+1],new long[4*S+1]},hi={new long[4*S+1],new long[4*S+1]};
 static long tested,credits;
 static void cell(int k,long den) {
  ++tested;
  int pp=(i+1)*V*R,tot=pp;bool seen=false;
  for(int l=0;l<j;l++) {
   int t=(1000-i)*(b[l]+1);tot+=t;
   if(!seen&&t<=pp){a[l]=pp;seen=true;}
   a[l+(seen?1:0)]=t;
  }
  if(!seen)a[j]=pp;
  int parity=j%2;
  int best=parity==1?2*S:1096*S/1000;
  int limit=1<<(j+1);
  for(int m=1;m<limit;m++){
   int z=0,p=0,g=0;
   for(int l=0;l<=j;l++){
    int x=a[l];
    if((m&(1<<l))!=0)z+=x;
    else{g=Math.Max(g,p+2*x);p+=x;}
   }
   if(7*z>=2*M)continue;
   int d=Math.Min(M-z,2*M-5*z);
   if(d<=2*g)continue;
   int h=(int)((long)S*(d-2*p)/(2*C));
   best=Math.Max(best,h);
  }
  long v=lo[parity][Math.Min(best,4*S)];
  if(v==0)return;
  for(int l=0;l<3;l++){
   long diff=v-prev[l,k];
   if(diff<=0)continue;
   long s=(diff<<j)/den;
   if(l==0&&s>0)++credits;
   tab[l,k]=checked(tab[l,k]+s);
  }
 }
 static void go(int h,int k,long den,int t,int mult){
  if(h==j){cell(k,den);return;}
  int limit=Math.Min(t,maxk-k-(j-h-1)*R);
  for(int v=R;v<=limit;v++){
   int m=(v==t)?mult+1:1;
   long y=den*(2*v+1);
   if(y>(Q<<j)*2/m)continue;
   b[h]=v;go(h+1,k+v,y*m,v,m);
  }
 }
 static void run(string line){
  int[] A=Array.ConvertAll(line.Split(),int.Parse);
  i=A[0];V=A[1];j=A[2];R=A[3];
  M=1000*V*R;C=(1000-i)*R;maxk=V*R/2-j;
  tab=new long[3,maxk+1];prev=new long[3,maxk+1];
  for(int l=0;l<3;l++)for(int k=0;k<=maxk;k++) {
   int z=(V*R-2*k)*S;
   int t=Math.Min((z+R-1)/R,(z+2*R-1)/(2*R)+A[4+l]);
   prev[l,k]=hi[j%2][Math.Min(4*S,Math.Max(0,t))];
  }
  tested=credits=0;
  go(0,0,1,maxk+1,0);
  Console.Write("{0} {1} {2} {3} {4}",i,V,j,tested,credits);
  for(int m=0;m<3;m++) {
   decimal total=0;
   for(int k=0;k<=maxk;k++){
    int t=V*R-2*k-2*j;
    total+=(decimal)tab[m,k]*t*t;
   }
   Console.Write(" "+total.ToString("0"));
  }
  Console.WriteLine();
 }
 public static void Main(){
  for(int s=0;s<=4*S;s++){
   long[] p=Array.ConvertAll(Console.ReadLine().Split(),long.Parse);
   lo[1][s]=p[0];hi[1][s]=p[1];
   long h=Math.Min(3*S,Math.Max(1,s)),y=176*Q/1000;
   lo[0][s]=Math.Max(y,2*Q-(2*Q*S+h-1)/h);
   hi[0][s]=Math.Max(y,2*Q-2*Q*S/h);
  }
  string line;while((line=Console.ReadLine())!=null)run(line);
 }
}