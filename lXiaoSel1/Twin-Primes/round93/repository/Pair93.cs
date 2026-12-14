// R93r-D. Replacement two-position prices; 1/(2R) levels, 1e-5 slopes.
using System;
public static class Pair93 {
 const int K=1024,R=140000,N=4*K;
 const long Q=10000000000L;
 public static void Run(bool upper,string amounts){
   int[] c=Array.ConvertAll(amounts.Split(','),int.Parse);
   if(c.Length!=N+1+(upper?1:0)||c[c.Length-1]!=0||c[0]>200000)throw new Exception();
   int last=c.Length-1, offset=(upper?3:2)*K-(upper?1:0);
   long[] pre=new long[c.Length];
   long Q0=4L*R*Q,unit=Q0*K,total=0,count=0;
   for(int v=R/28;v<R/7;v++){
     int V=v+1;
     for(int i=0;i<last;i++){
       int den=2*v*(offset+i+1);
       pre[i+1]=pre[i]+(c[i]-c[i+1])*((unit+den-1)/den);
     }
     for(int u=Math.Max(v+1,R/14);u<R/5;u++){
        int U=u+1;
        int bl=Math.Max(8*R/7,R+u),bh=Math.Max(8*R/7,R+U);
        if(!upper&&2*U+6*V>=bl)break;
        int s=u+v, d=Math.Min(R+s,2*R-3*(s+2))-2*s;
        int b=(upper?6*R/5:bh)-2*s;
        if(d<=b)continue;
        int lo=Math.Max(0,(K*b)/(2*v)-offset);
        if(lo>=last)continue;
        int hi=Math.Min(last,Math.Max(0,(K*d-1)/(2*v)-offset));
        long pay=c[lo]*(Q0/b)+pre[lo]-pre[hi]-c[hi]*((Q0+d-1)/d);
        if(pay>0)total=checked(total+pay/((long)U*V));
        count++;
     }
   }
   Console.WriteLine((upper?"upper":"lower")+" "+count+" "+total);
 }
}
