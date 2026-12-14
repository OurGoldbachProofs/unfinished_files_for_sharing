using System;
class Gain43 {
 const int S=10000;
 const long Q=1000000000000;
 static int i,V,R,j,M,C,maxk,target;
 static int[] b=new int[8],a=new int[8],x=new int[128],l=new int[256],r=new int[256],y=new int[256];
 static long[,] prev,tab;
 static long[][] lo={new long[120001],new long[120001]},hi={new long[120001],new long[120001]};
 static long tested,credits;
 static int Range(int h,int nt){
    int end=0;
    for(int d=0;d<nt;d++){
       if(end<l[d])break;
       if(y[d]>=h)end=Math.Max(end,r[d]);
    }
    return end;
 }
 static int walk(int t,int f,int cut,int par){
  int U=(5*M-3*cut)/8;
  if(par==0)U=Math.Max(U,(5*M+f)/9);
  int nt=0;
  for(int m=0;m<=t;m++){
    int p=x[m]; if(p>target)continue;
    int rem=t^m;
    int h=0,h2=0;
    for(int s=rem;;s=(s-1)&rem){
       int b0=x[s];
       h=Math.Max(h,Math.Min((M+b0)/2,M-(3*b0+1)/2));
       if(3*b0<=2*(M-U))h2=Math.Max(h2,Math.Min(U,M-U+b0));
       if(s==0)break;
    }
    if(h<f&&h2<f)continue;
    int d=nt;
    int add=(h2>=f&&h<U?1:0)+(h>=f?1:0);
    while(d>0&&l[d-1]>p){l[d+add-1]=l[d-1];r[d+add-1]=r[d-1];y[d+add-1]=y[d-1];--d;}
    nt+=add;
    if(h>=f){l[d]=p;r[d]=p+h-f;y[d]=h;d++;}
    if(h2>=f&&h<U){l[d]=p;r[d]=p+h2-f;y[d]=U;}
  }
  // maximum bottleneck of a left-to-right cover
  int w=5*M/8;
  while(w>f){
     int reach=Range(w,nt);
     if(reach>=target)return w-f;
     int nx=0;
     for(int d=0;d<nt&&l[d]<=reach;d++)if(r[d]>reach)nx=Math.Max(nx,y[d]);
     w=nx;
  }
  return 0;
 }
 static long upgraded,ex;
 static int[] take=new int[281];static int height;
 static long offer(int n,int f,int cut,int parity) {
    if(5*M/8-f<=(parity==1?2*cut:cut))return lo[parity][0];
    int z=(int)((long)S*walk(n,f,cut,parity)/cut);
    return lo[parity][Math.Min(z,12*S)];
 }
 // extract least remaining label through a reciprocal grid.
 static long jump(int t,int f,int par,long baseline){
    if(j!=1)throw new Exception();if(i<75)return baseline;
    int B=320;
    long best=baseline*B, debit=0;
    int H=B*3;
    for(int h=B;h<=H;h++) {
       int c=(int)(((long)C*B+h-1)/h);
       if(h>B){
          long v=offer(t,f,c,par);
          if(height>0)v=Math.Max(v,lo[1][Math.Min(12*S,(int)((long)height*S/c))]);
          best=Math.Max(best,(v-(par==1?0:2*Q))*h-debit+(par==1?0:2*Q*B));
       }
       if(h==H)break;
       for(int m=0;m<=t;m++)x[t+1+m]=x[m]+c;
       long y=offer(2*t+1,f+c,c,1-par);
       debit+=(par==1?2*Q:0)-y;
    }
    return Math.Min((par==1?Q:2*Q),best/B);
 }
 static void cell(int k,long den) {
  ++tested;
  a[0]=(i+1)*V*R;
  int t=1;
  for(int h=0;h<j;h++)a[h+1]=(1000-i)*(b[h]+1);
  for(int h=0;h<=j;h++){
    for(int d=0;d<t;d++)x[d+t]=x[d]+a[h];t*=2;
  }
  int f=x[--t];
  int par=j&1;
  long v=offer(t,f,C,par);
  if(v<=0&&par==0)v=lo[0][0];
  int q=(a[1]+V*R-1)/(V*R);height=(q<=280)?Math.Max(0,(take[q]-i-1-q)*V*R):0;
  if(height>0){long tmp=lo[1][Math.Min(12*S,(int)((long)height*S/C))];if(tmp>v){ex++;v=tmp;}}
  long vv=(j==1&&V==7&&k+1>3*R)?v:jump(t,f,par,v);
  if(vv>v)++upgraded;
  v=vv;
  if(v<=0)return;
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
  target=(M+2)/3;
  tab=new long[3,maxk+1];prev=new long[3,maxk+1];
  for(int l=0;l<3;l++)for(int k=0;k<=maxk;k++) {
   int z=(V*R-2*k)*S;
   int t=Math.Min((z+R-1)/R,(z+2*R-1)/(2*R)+A[4+l]);
   prev[l,k]=hi[j%2][Math.Min(12*S,Math.Max(0,t))];
  }
  tested=credits=upgraded=ex=0;
  for(int h=1;h<=280;h++)take[h]=A[6+h];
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
  Console.WriteLine(" "+upgraded+" "+ex);
 }
 public static void Main(){
  for(int s=0;s<=12*S;s++){
   long[] p=Array.ConvertAll(Console.ReadLine().Split(),long.Parse);
   lo[1][s]=p[0];hi[1][s]=p[1];
   lo[0][s]=2*Q-p[3];
   hi[0][s]=2*Q-p[2];
  }
  string line;while((line=Console.ReadLine())!=null)run(line);
 }
}