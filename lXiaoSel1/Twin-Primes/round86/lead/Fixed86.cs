using System;
public static class Fixed86
{
    static int M(int x,int y){return x>y?x:y;}
    static int C(int p,int P,int r){return Math.Min(40*(r-P),16*r+24*p);}
    static int F(int p,int P,int r){return Math.Min(20*(r+p),40*r-60*P);}
    static int E(int p,int P,int u,int U,int r){return P<=u?25*r-40*(U-p):0;}
    // R multiple of 1000. Level scale 40R; exponent scale R; g scale 1e7.
    public static void Run(int R,int stride,string low,string high)
    {
        checked
        {
            if(R%1000!=0||R<1000||R>10000||(128%stride)!=0) throw new ArgumentException("bad mesh");
            long[] lo=Array.ConvertAll(low.Split(','),long.Parse);
            long[] hi=Array.ConvertAll(high.Split(','),long.Parse);
            for(int l=206;l<334;l+=stride)
            {
                int u=R*l/1000,U=R*(l+stride)/1000;
                long n=0; string s=l.ToString();
                for(int k=R/5;k<206*R/1000;++k)
                {
                    int K=k+1;
                    long gain=0;
                    int cv=E(k,K,u,U,R);
                    for(int i=R*101/1000;i<k;++i)
                    {
                        int I=i+1;
                        int base0=M(cv,C(u+i,U+I,R));
                        base0=M(base0,E(k+i,K+I,u,U,R));
                        for(int j=35*R/1000; j<i && j<106*R/1000; ++j)
                        {
                            int J=j+1;
                            int D=M(F(k+j,K+J,R),F(i+j,I+J,R));
                            D=M(D,base0);
                            D=M(D,C(u+j,U+J,R));
                            D=M(D,C(u+i+j,U+I+J,R));
                            D=M(D,E(k+j,K+J,u,U,R));
                            D=M(D,E(i+j,I+J,u,U,R));
                            D=Math.Min(D,40*(k+i+5*j));
                            if(D<=20*(R+K)) continue;
                            int a1=D-40*(K+I+J);
                            if(a1<=80*J || 4*J>=R-K-2*I) continue;
                            int b2=20*(R-k)-40*(i+j);
                            int nl=(10000*a1)/(40*J)-20000;
                            int nh=(b2<=80*j?0:(10000*b2+(40*j-1))/(40*j)-20000);
                            long v=lo[nl]*j-hi[nh]*J;
                            if(v<=0) continue;
                            long z=(R*1000L*v)/((long)j*J*I*J);
                            if(z>0){gain+=z; ++n;}
                        }
                    }
                    s+=" "+gain;
                }
                Console.WriteLine(s+" "+n);
            }
        }
    }
}
