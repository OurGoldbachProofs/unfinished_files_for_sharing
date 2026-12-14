using System;
class Band45 {
 const int N=1000; 
 static int[] b=new int[512];
 static int calls,xL,xR;
 static bool allows(int t,int cap,int T) {
   int y0=2*T-N, y1=2*(N-T)/3, f=b[t], D=T-f;
   if(D<0||8*T>5*N)return false;

   for(int j=0;j<=t;j++) {
     int L=b[j];
     if(L>xL)continue;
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
        if(a<=xL&&h>=xR)return true;
       }
       if(s==0)break;
     }
     if(here>=xR)return true;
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
 public static void Main(){
   const int k=4, step=1;
   for(int i=142;i<=395;i++){
     xL=i;xR=i+1;
     Console.Write("{0}",i);
     calls=0;
     int top=600;
     for(int T=625;T>600;T--)if(explore(0,T,210,1,k,step)){top=T;break;}
     Console.Write(" "+top);
     for (int p=201;p<=208;p++){
        b[1]=p;
        int m=600;
        for(int T=625;T>600&&T>3*p;T--)if(explore(1,T-p,p,0,k,step)){m=T;break;}
        Console.Write(" "+m);
     }
     Console.WriteLine(" "+calls);
   }
 }
}