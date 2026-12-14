using System;

public static class Band86
{
    // The log table has units 10^-7. All exponents use units of 1/R;
    // D,a,b use units 1/(8R). The y,z integral has units 10^-10.
    public static void Run(int R, string low, string high)
    {
        checked
        {
            if(R<1000 || R>20000 || R%1000!=0) throw new ArgumentException("bad mesh");
            long[] lo=Array.ConvertAll(low.Split(','),long.Parse);
            long[] hi=Array.ConvertAll(high.Split(','),long.Parse);
            if(lo.Length!=20001 || hi.Length!=20001) throw new ArgumentException("bad g table");
            for(int k=R/5;k<202*R/1000;++k)
            {
                int K=k+1;
                long gain=0, n=0;
                for(int i=R*101/1000;i<191*R/1000;++i)
                {
                    int I=i+1;
                    for(int j=35*R/1000; j<i && j<106*R/1000; ++j)
                    {
                        int J=j+1;
                        int A=Math.Min(4*(R+k+j),8*R-12*(K+J));
                        if(A<=8*(K+J+2*I)) A=0;
                        int B=Math.Min(Math.Min(4*(R+i+j),8*R-12*(I+J)),Math.Min(8*(R-K-I),5*R-3*(K-i)));
                        if(B<=8*(2*K+I)) B=0;
                        int D=Math.Max(A,B);
                        if(D<=4*(R+K)) continue;
                        int a1=D-8*(K+I+J), a2=D-8*(k+i+j);
                        if(a1<=16*J || a2>32*j) continue;
                        int b2=4*(R-k)-8*(i+j);
                        int nl=(10000*a1)/(8*J)-20000;
                        int nh=(b2<=16*j?0:(10000*b2+(8*j-1))/(8*j)-20000);
                        long v=lo[nl]*j-hi[nh]*J;
                        if(v<=0) continue;
                        long z=(R*1000L*v)/((long)j*J*I*J);
                        if(z>0){ gain+=z; ++n; }
                    }
                }
                Console.WriteLine("{0} {1} {2}", k, n, gain);
            }
        }
    }
}
