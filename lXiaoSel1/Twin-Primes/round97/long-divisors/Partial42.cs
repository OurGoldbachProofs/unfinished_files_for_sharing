using System;
class Partial42 {
 const int S=10000;
 const long Q=1000000000000;
 static int i,V,R,j,M,C,maxk,target;
 static int[] b=new int[8],a=new int[8],x=new int[128],l=new int[256],r=new int[256],y=new int[256];
 static long[,] prev,tab;
 static long[][] lo={new long[120001],new long[120001]},hi={new long[120001],new long[120001]};
 static long tested,credits,improved;
 static int Range(int h,int nt){
    int end=0;
    for(int d=0;d<nt;d++){
       if(end<l[d])break;
       if(y[d]>=h)end=Math.Max(end,r[d]);
    }
    return end;
 }
 static int walk(int t,int f){
  int U=(5*M-3*C)/8;
  if((j&1)==0)U=Math.Max(U,(5*M+f)/9);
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
  if(par==1&&5*M/8-f<=2*C)return;
  int best=(int)((long)S*walk(t,f)/C);
  long v=lo[par][Math.Min(best,12*S)];
  // Omega(d)=2. Price a fraction on the composite residual.
  if(j!=2)throw new Exception();
  int y0=b[1],z=b[0],g=V*R,gg=g-2*k;
  int spare=z*100;
  if(i<132 && 1000*y0<154*g && 100*(z+1)>=17*(g-y0-1))
     spare=Math.Max(0,spare-19*(g-y0));
  long r0=Math.Min(S,8L*S*spare*y0/(100L*gg*gg));
  long w=164000000000L+3243310000000L*R/(g-k);
  for(int m=0;m<3;m++){
      long baseline=Math.Max(v,prev[m,k]);
      long extra=r0*Math.Max(0,w-baseline)/S;
      if(m==0&&extra>0)++improved;
      long diff=(baseline-prev[m,k])+extra;
      if(diff<=0)continue;
      long s=(diff<<j)/den;
      if(m==0&&s>0)++credits;
      tab[m,k]=checked(tab[m,k]+s);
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
  tested=credits=improved=0;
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
  Console.WriteLine(" "+improved);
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