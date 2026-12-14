using System;
class Prefix43 {
 const int N=1000; 
 static int[] b=new int[512],lo=new int[4096],hi=new int[4096];
 static int calls;
 static bool allows(int t,int cap,int T) {
   int y0=2*T-N, y1=2*(N-T)/3, f=b[t], D=T-f;
   if(D<0||8*T>5*N)return false;
   int r=-1;
   for(int j=0;j<=t;j++) {
     int L=b[j];
     if(3*L>N)continue;
     int here=-1;
     for(int s=t^j;;s=(s-1)&(t^j)){
       int B=b[s]; if(B<=y1){
        int R=f-L-B;
        int fixedMid=Math.Min((N+B)/2,N-(3*B+1)/2);
        if(fixedMid>=T)here=Math.Max(here,L+fixedMid-f);
        if(y1-y0>=cap)here=Math.Max(here,L+Math.Min(T,N-T+B)-f);
        int z=Math.Min(5*N/8-T,Math.Min(N-(3*B+1)/2-T,(N-T-L-R)/2));
        if(N-T>=L+R)here=Math.Max(here,L+z);
        int a=Math.Max(L,T-y1-R);
        int h=Math.Min(N-T-R,T-B-R);
        if(h>=a){
          if(a==L)here=Math.Max(here,h);
          else if(a*3<=N){lo[++r]=a;hi[r]=h;}
        }
       }
       if(s==0)break;
     }
     if(here>=L){if(L==0&&here*3>=N)return true;lo[++r]=L;hi[r]=here;}
   }
   int x=0,z0=-1;
   while(x>z0){
     z0=x;
     for(int i=0;i<=r;i++)if(lo[i]<=x&&hi[i]>x){
       x=hi[i];
       if(3*x>=N)return true;
     }
   }
   return false;
 }
 static bool explore(int t,int d,int c,int par,int m,int step) {
   ++calls;
   int T=b[t]+d;
   if(8*T>5*N)return false;
   int end=Math.Min(c,(d-1)/(2+par)+1);
   if(allows(t,end,T))return true;
   int g=(5*N-8*T)/3;
   if(g<=0||m<=0||!allows(t,g,T))return false;
   for(int a=g;a<end;a+=step) {
     int w=Math.Min(a+step,end);
     if((2+par)*a>=d)break;
     for(int i=0;i<=t;i++)b[t+1+i]=b[i]+w;
     if(!explore(2*t+1,d-a,w,1-par,m-1,step))return false;
   }
   return true;
 }
 public static void Main() {
    const int top=622,k=4,step=1;
    for(int i=52;i<=142;i++){
       int V=Math.Max(7,999/i),p=i+1,c=(1000-i+V-1)/V;
       b[1]=p;
       calls=0;
       int unit=600;
       for(int T=top;T>600;T--){
         if(explore(1,T-p,c,1,k,step)){unit=T;break;}
       }
       Console.Write("{0} {1}",i,unit);
       for(int q=1;q<=280;q++){
          int best=0;b[2]=q;b[3]=p+q;
          if(q>=c)for(int T=top;T>=570;T--){
             if(T-p-q<=2*c)break;
             if(explore(3,T-p-q,c,0,k,step)){best=T;break;}
          }
          Console.Write(" "+best);
       }
       Console.WriteLine(" "+calls);
    }
 }
}