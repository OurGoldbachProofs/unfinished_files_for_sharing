// R85b. Directed integer lower certificate on the additional positions 6..15.
using System;
public static class Price85 {
    const long Q=10000000000000L;
    public static void Check(int R, int step,string priceUpper,string priceLower) {
        checked {
            int[] up=Array.ConvertAll(priceUpper.Split(','),int.Parse);
            int[] dn=Array.ConvertAll(priceLower.Split(','),int.Parse);
            if(R<600 || R%6!=0 || R>4200 || step<=0 || up.Length!=258 || dn.Length!=385)throw new Exception();
            int top=R/2, dim=top+2,stop=13;
            long[] w=new long[(R+1)*dim],nxt=new long[(R+1)*dim];
            long[] total=new long[stop+1], vol=new long[dim];
            for(int L=R/100;L<R/6;L+=step){
                int J=Math.Min(L+step,R/6);
                Array.Clear(w,0,w.Length);
                for(int i=L+1;2*(i+1)+J<R;i++)w[dim*i+i]=Q/(i+1);
                for(int m=2;m<=stop;m++){
                    Array.Clear(nxt,0,nxt.Length);
                    bool upper=m%2==0;
                    int add=upper?2:J+1, f=upper?3:2;
                    for(int prev=L+1;prev<R;prev++){
                        long sum=0;
                        for(int i=Math.Min(top-1,prev-1);i>L;i--){
                            sum+=w[prev*dim+i+1];
                            if(sum>0 && prev+m+f*i+add<R)nxt[(prev+i)*dim+i]=sum/(i+1);
                        }
                    }
                    var tmp=w;w=nxt;nxt=tmp;
                    if(m<4)continue;
                    long M=upper?1000:10000;
                    for(int y=L;y<J;y++){
                        int a0=Math.Max(y+2,(R-2*y)/6+1);
                        for(int a=a0;a<=Math.Min(top,R/m);a++){
                            long area=0;
                            for(int t=1;t<=R/33;t++){
                                int U=Math.Min(Math.Min(2*y-10*t,R-6*(y+1)-3*t),
                                        Math.Min(6*a+2*y-R-7*t,6*(a-y-1)));
                                if(U<=0)break;
                                area+=U;
                            }
                            vol[a]=area;
                        }
                        for(int S=Math.Max(m*a0,R-6*y);S<R;S++){
                            if(!upper && S+m+3*(y+1)>=R)break;
                            int b=2*R-2*S-y;
                            if(b<=0)break;
                            int ix=(128*b+2*y-1)/(2*y);
                            if(ix>640)continue;
                            int c=upper?up[Math.Max(0,ix-384)]:dn[Math.Max(0,ix-257)];
                            if(c<=0)continue;
                            long A=0;
                            for(int a=a0;a<=S/m;a++)A+=w[S*dim+a]*vol[a];
                            if(A==0)continue;
                            decimal num=10m*c*A,den=(decimal)M*(y+1)*b*b;
                            total[m]+=(long)((num-num%den)/den);
                        }
                    }
                }
            }
            Console.WriteLine("R "+R+" step "+step+" Q "+Q+" totals "+String.Join(",",total));
        }
    }
}
