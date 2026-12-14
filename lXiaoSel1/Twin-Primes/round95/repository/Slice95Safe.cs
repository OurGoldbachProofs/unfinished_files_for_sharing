// R95r-A. Price the derivative slab, w=Y-v. All arithmetic is integral.
using System;
public class Slice95Safe {
  const long Q=10000000000000L, priceScale=10000000000L;
  public static void Run(int R,int block,string upper,string lower){
    checked {
      int[] up=Array.ConvertAll(upper.Split(','),int.Parse),dn=Array.ConvertAll(lower.Split(','),int.Parse);
      const int K=256;
      if(R<600||R>8400||R%12!=0||block<1||up.Length!=4*K+2||dn.Length!=4*K+1)throw new Exception();
      int top=R/3,dim=top+3, stop=16;
      long[] wei=new long[(R+1)*dim],buf=new long[(R+1)*dim];
      long[] mass=new long[dim],ex=new long[dim];
      long[] total=new long[stop+1],partial=new long[stop+1];
      // work one block in w at a time
      for(int L=Math.Max(4,R/144);L<R/6;L+=block){
        int J=Math.Min(R/6,L+block);
        Array.Clear(wei,0,wei.Length);
        for(int i=L+1;3*(i+1)<R;i++)wei[i*dim+i]=Q*2/(2*i+1);
        for(int m=2;m<=stop;m++){
          Array.Clear(buf,0,buf.Length);
          bool odd=m%2==1;
          int extra=odd?2:J+1,f=odd?3:2;
          for(int prev=L+1;prev<R;prev++){
            long sum=0;
            for(int i=Math.Min(top-1,prev-1);i>L;i--){
              sum+=wei[prev*dim+i+1];
              if(sum>0 && prev+m+f*i+extra<R)buf[(prev+i)*dim+i]=2*sum/(2*i+1);
            }
          }
          var tmp=wei;wei=buf;buf=tmp;
          if(m<5)continue;
          for(int S=m*(L+1);S<R;S++){
            int end=S/m;
            if(end>=top)throw new Exception();
            if(end<=L+2)continue;
            mass[end+1]=ex[end+1]=0;
            for(int i=end;i>L;i--){
              long val=wei[S*dim+i];
              mass[i]=mass[i+1]+val; ex[i]=ex[i+1]+val*i;
            }
            if(mass[L+1]==0)continue;
            for(int w=L;w<J;w++){
              int x=R-S-w;
              int from=Math.Max(0,(x+6)/7-w);
              int to=Math.Min(Math.Min(w-1,end-3-w),(R/2-3*w-9)/5);
              if(!odd)to=Math.Min(to,(x-m-6)/2-w);
              if(to<from)continue;
              for(int v=from;v<=to;v++){
                int y=w+v,d=R/2-3*w-5*v-8;
                if(d<=0||(!odd&&S+m+3*(y+2)>=R))continue;
                if(x<=y)break;
                int ix=(K*x+y-1)/y;
                int c;
                if(odd){ if(ix>7*K)continue; c=up[Math.Max(0,ix-3*K)];}
                else { if(ix>6*K)continue; c=dn[Math.Max(0,ix-2*K-1)];}
                if(c<=0)continue;
                int l=y+2,k=Math.Min(end,l+d/3);
                long m0=mass[l+1];
                if(m0<=0)break;
                long part=3*(ex[l+1]-ex[k+1]-(mass[l+1]-mass[k+1])*l)+d*mass[k+1];
                long q=part/(3*R/2+d);
                if(q==0)continue;
                // Jensen on -log(1-z), dropping the positive cubic and higher terms
                long z=q+q*(512*q/m0)/1024;
                long price=(4L*R*c*(priceScale/100000))/((long)x*x*(y+2));
                partial[m]+=z*price;
                if(partial[m]>=1000000000000000000L){
                    total[m]+=partial[m]/priceScale;
                    partial[m]%=priceScale;
                }
              }
            }
          }
        }
      }
      long all=0;for(int m=5;m<=stop;m++){total[m]+=partial[m]/priceScale;all+=total[m];}
      Console.WriteLine(R+" "+block+" "+all+" "+String.Join(" ",total));
    }
  }
}
