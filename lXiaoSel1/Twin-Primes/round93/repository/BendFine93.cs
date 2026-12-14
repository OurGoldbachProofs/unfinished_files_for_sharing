// R93r-D. Third position on T. Level unit 1/(8R), money 1e-15.
using System;
using System.Runtime.CompilerServices;
public class BendFine93 {
 const int K=1024,N=4*K;
 const long Q=10000000000L;
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static int T(int R,int t){return Math.Min(R+t,2*R-3*t);}
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static int Parent(int R,int u,int v){
   return Math.Max(Math.Max(R+u,8*R/7),2*R-3*(u+v));
 }
 [MethodImpl(MethodImplOptions.AggressiveInlining)]
 static long Pay(int w,int i,int end,int[] c,long[] pre,long unit){
   int j=Math.Min(N+1,Math.Max(i,(K*end-1)/(8*w)-3*K+1));
   return pre[j]-pre[i]+c[j]*((unit+end-1)/end);
 }
 public static void Run(int R,string amounts){
   int[] c=Array.ConvertAll(amounts.Split(','),int.Parse);
   if(c.Length!=N+2 || R%280!=0||R<2800||R>28000|| c[N+1]!=0|| c[0]!=100000)throw new Exception();
   long unit=16L*R*Q,total=0,count=0,sw=0;
   var pre=new long[N+2];var next=new long[N+2];
   for(int w=R/56;w<R/7;w++){
     for(int i=0;i<=N;i++){
       int den=8*w*(3*K+i);
       pre[i+1]=pre[i]+(c[i]-c[i+1])*((unit*K+den-1)/den);
       den+=8*(3*K+i);
       next[i+1]=next[i]+(c[i]-c[i+1])*((unit*K+den-1)/den);
     }
     for(int v=w+1;v<R/7;v++){
       int x=v+w,l=T(R,x),h=T(R,x+2);
       for(int u=Math.Max(R/4-v,v+1);u<R/4;u++){
         int b=Math.Max(R+u,8*R/7);
         if(2*(u+1)+6*(v+1)>=b)break;
         int s=x+u;
         int A=Parent(R,u,v)+Parent(R,u+1,v)+Parent(R,u,v+1)+Parent(R,u+1,v+1)-8*s-12;
         if(A>=28*(2*w+1)||A>=5*R-8*s-12)continue;
         int a=T(R,u+w),d=T(R,u+w+2);
         bool use=false;
         if(4*(u+1)+2*(x+2)<Math.Min(l,h) &&l+h>a+d){a=l;d=h;use=true;}
         int e=4*a-8*s, f=4*d-8*(s+3);
         if(e+f<=2*A || f<=0)continue;
         if(e<f || f<100) throw new Exception();
         int i=Math.Max(0,(K*A)/(4*(2*w+1))-3*K+1);
         long val=2L*c[i]*(unit/A)-Pay(w,i,e,c,pre,unit)-Pay(w+1,i,f,c,next,unit);
         if(val>0){
           count++;
           if(use)sw++;
           total=checked(total+val/(2L*(w+1)*(v+1)*(u+1)));
         }
       }
     }
   }
   Console.WriteLine(R+" "+count+" "+sw+" "+total);
 }
}
