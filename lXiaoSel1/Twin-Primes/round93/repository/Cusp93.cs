// R93r centres. M=1e5, integer monetary unit 1e-15.
using System;
using System.Runtime.CompilerServices;
public static class Cusp93 {
 const int K=512;
 const long Q=10000000000L;
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static int T(int R,int x){return Math.Min(10*(R+x),20*R-30*x);}
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static int C(int R,int x,int y){return Math.Min(8*R+12*x,20*(R-y));}
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static void Wide(ref int a,ref int b,int R,int lo,int hi){
   int x=C(R,lo,lo),y=C(R,hi,hi);Offer(ref a,ref b,Math.Max(x,y),Math.Min(x,y));
 }
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static void Offer(ref int a,ref int b,int lo,int hi){
   if(lo+hi>a+b){a=lo;b=hi;}
 }
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static long Pay(int r,int i,int end,int[] cost,long[] pre,long unit){
   int j=Math.Min(4*K,Math.Max(i,(K*end-1)/(20*r)-2*K));
   return pre[j]-pre[i]+cost[j]*((unit+end-1)/end);
 }
 public static void Run(int R,int low,int high,string slopes){
   if(R<2000||R>8000||R%2000!=0||low<278||high>305||low>=high)throw new Exception();
   int[] c=Array.ConvertAll(slopes.Split(','),int.Parse);
   if(c.Length!=4*K+1 || c[4*K]!=0 || c[0]>200000)throw new Exception();
   long unit=40L*R*Q;
   int n=high-low;
   var sum=new long[n]; var ct=new long[n];
   long[] pre=new long[4*K+1],next=new long[4*K+1];
   for(int r=R/40;r<R/8;r++){
     for(int i=0;i<4*K;i++){
       int upper=(2*K+i+1)*20*r;
       pre[i+1]=pre[i]+(c[i]-c[i+1])*((unit*K+upper-1)/upper);
       upper+=20*(2*K+i+1);
       next[i+1]=next[i]+(c[i]-c[i+1])*((unit*K+upper-1)/upper);
     }
     for(int q=r+1;q<R/5;q++){
       for(int p=q+1;p<R/5;p++){
         int s=p+q+r,w=p+q;
         int hi=Math.Max(12*R,Math.Min(10*(R+w+2),20*R-30*w));
         int mn=Math.Max(12*R,Math.Min(T(R,w),T(R,w+2)));
         int B=Math.Max(12*R,T(R,w+1));
         if(Math.Min(T(R,w),T(R,w+2))<12*R) B=hi;
         int A=mn-20*(s+3)>=40*(r+1)?B-20*s-30:
          (hi-20*s<=40*r?40*r+20:(Math.Max(hi-20*s-60,40*r+40)+Math.Max(hi-20*s,40*r))/2);
         if(A>=25*R/2-20*s-30||A>=60*(2*r+1))continue;
         int i0=Math.Max(0,K*A/(10*(2*r+1))-2*K);
         long credit=2L*c[i0]*(unit/A);
         int a0=T(R,s),b0=T(R,s+3);
         Offer(ref a0,ref b0,T(R,p+r),T(R,p+r+2));
         Offer(ref a0,ref b0,T(R,q+r),T(R,q+r+2));
         long den=2L*(p+1)*(q+1)*(r+1);
         for(int t=0;t<n;t++){
           int l=(low+t)*(R/1000),h=Math.Min(l+R/1000,609*(R/2000));
           int a=a0,b=b0;
           Wide(ref a,ref b,R,l+r,h+r+1);
           Wide(ref a,ref b,R,l+q,h+q+1);
           Wide(ref a,ref b,R,l+p,h+p+1);
           int cut=w+2<=l?w:(p+r+2<=l?p+r:(q+r+2<=l?q+r:0));
           if(s+3<=l) {
             int u=25*R/2-20*(h-s);Offer(ref a,ref b,u+20*(h-l),u+60);
           }else if(cut>0){
             int u=25*R/2-20*(h-cut);Offer(ref a,ref b,u+20*(h-l),u+40);
           }
           int end1=a-20*s,end2=b-20*(s+3);
           if(end1+end2<=2*A || end2<=0)continue;
           if(end1<end2)throw new Exception();
           long delta=credit-Pay(r,i0,end1,c,pre,unit)-Pay(r+1,i0,end2,c,next,unit);
           if(delta>0){sum[t]=checked(sum[t]+delta/den);ct[t]++;}
         }
       }
     }
   }
   for(int t=0;t<n;t++)Console.WriteLine((low+t)+" "+sum[t]+" "+ct[t]);
 }
}
