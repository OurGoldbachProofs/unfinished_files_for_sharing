// R95r-B: the preceding odd cubic failed at b, but was paid at D0.
using System;
public class Late95{
 const long Q=10000000000000L,Scale=10000000000L;
 public static void Run(int R,string upper){
  checked{
   const int K=256,last=15;
   int[] up=Array.ConvertAll(upper.Split(','),int.Parse);
   if(R<600||R>9600||R%12!=0||up.Length!=4*K+2)throw new Exception();
   int top=R/3,dim=top+3,min=(2*R+6*last-6)/(6*last-5);
   long[] dp=new long[(R+1)*dim],buf=new long[dp.Length];
   long[] suf=new long[dim],ex=new long[dim];
   long[] total=new long[last+1];long hit=0;
   for(int i=min;3*(i+1)<R;i++)dp[i*dim+i]=2*Q/(2*i+1);
   for(int m=2;m<=last;m++){
    int amin=(2*R+6*m-6)/(6*m-5);
    if(m>=5&&m%2==1){
     Array.Clear(buf,0,buf.Length);
     for(int p=(m-1)*amin;p<R;p++){
      int end=Math.Min(top-1,p/(m-1));
      suf[end+1]=0;
      for(int i=end;i>=amin;i--)suf[i]=suf[i+1]+dp[p*dim+i];
      // p = S-a, a<x_{m-1}<2a
      for(int a=Math.Max(amin,(R-p+2)/3);a<end&&p+3*a<=R+R/12;a++){
       if(p+a>=R)break;
       buf[(p+a)*dim+a]=2*(suf[a+1]-suf[Math.Min(end+1,2*a)])/(2*a+1);
      }
     }
     long partial=0;
     for(int S=m*amin;S<R;S++){
      int end=S/m,start=Math.Max(amin,(R-S+1)/2);
      if(start>end)continue;
      suf[end+1]=ex[end+1]=0;
      for(int a=end;a>=start;a--){
       long val=buf[S*dim+a];
       suf[a]=suf[a+1]+val;ex[a]=ex[a+1]+a*val;
      }
      if(suf[start]==0)continue;
      for(int v=0;v<R/16;v++){
       int d=2*R-2*S-2*m-7;
       int hi=Math.Min(end,Math.Min((R/2+d-1)/7,(d+2*v-1)/4));
       int ymax=Math.Min(hi-2,(R/2-2*v-6)/3);
       int cut1=(R/2-2*v)/3;
       int first=Math.Max(2*v+2,(R-S+v+8)/8);
       if(d+2*v<=0||hi<start||first>ymax)continue;
       for(int y=first;y<=ymax;y++){
        int lo=Math.Max(start,y+2),L=3*y+2*v+5;
        long mass=suf[lo]-suf[hi+1];
        if(mass<=0)break;
        int x=R-S+v+1-y;
        int c=up[Math.Max(0,(K*x+y-1)/y-3*K)];
        if(c<=0)continue;
        int a1=Math.Min(hi+1,Math.Max(lo,1+cut1));
        int a2=Math.Min(hi+1,Math.Max(lo,1+(L+d)/7));
        long cap=3*(ex[lo]-ex[a1])+2*v*(suf[lo]-suf[a1])+(R/2)*(suf[a1]-suf[hi+1]);
        long low=L*(suf[lo]-suf[a2])+7*(ex[a2]-ex[hi+1])-d*(suf[a2]-suf[hi+1]);
        if(cap<=low||x<y)throw new Exception();
        long q=(cap-low)/(2*R-L);
        long z=q+q*(512*q/mass)/1024;
        long price=(4L*R*c*(Scale/100000))/((long)x*x*(y+1));
        partial+=z*price;hit++;
        if(partial>=1000000000000000000L){total[m]+=partial/Scale;partial%=Scale;}
       }
      }
     }
     total[m]+=partial/Scale;
    }
    if(m==last)break;
    Array.Clear(buf,0,buf.Length);
    for(int p=(m-1)*min;p<R;p++){
     long sum=0;
     for(int i=Math.Min(top-1,p/(m-1)-1);i>=min;i--){
      sum+=dp[p*dim+i+1];
      if(p+i>=R)continue;
      if(sum>0&&(m%2==0||p+m+3*i+2<R))buf[(p+i)*dim+i]=2*sum/(2*i+1);
     }
    }
    var tmp=dp;dp=buf;buf=tmp;
   }
   long all=0;for(int m=5;m<=last;m++)all+=total[m];
   Console.WriteLine(R+" "+hit+" "+all+" "+String.Join(" ",total));
  }
 }
}
