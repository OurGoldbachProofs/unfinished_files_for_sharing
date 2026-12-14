// R96 LD36. Nonnegative cubature on four groups. x64, binary64.
using System;
using System.IO;
using System.Globalization;
sealed class Cube36 {
    static int K,N,D,G; static double V;
    static double[] X,Y,W; static double[][][] H;
    static long evals;
    static double Read(StreamReader f){
        double x=BitConverter.Int64BitsToDouble(long.Parse(f.ReadLine()));
        if(x<0 || x>=1e40 || double.IsNaN(x))throw new Exception("sign");
        return x;
    }
    static double density(int j,double y){
        if(j==0)return 1;
        int m=(int)(y*G);
        double t=m+1.0-y*G;
        double[] a=H[j][m];
        double x=a[D];
        for(int i=D-1;i>=0;i--) x=x*t+a[i];
        for(int i=1;i<j;i++)x*=y;
        return x;
    }
    static void block(int p,int q,int r,int z,int which){
        // p=intersection, q=left only (>=r=right only), z=neither.
        // A=a-P, B=b-P. outer C=z-p; branches [0,C]x2, [C_+,a].
        double a=V/2-p-q,b=V/2-p-r,c=z-p;
        double lo=which==2?Math.Max(0,c):0, len=(which==2?a:c)-lo;
        if(len<=0 || (which==1&&q==0) || (which==2&&p==0))return;
        int ip=(p>0?N:1),iq=(q>0?N:1),ir=(r>0?N:1);
        double sum=0;
        for(int i=0;i<ip;i++){
            int id=p>0?i:N;
            double P=lo+len*X[id],Z0=lo-c+len*X[id];
            double A=(which==2?0:a-c)+len*Y[id],B=b-a+A;
            double hp=density(p,P)*(p>0?len:1)*W[id];
            double da=(which==2?A:(which==1?len*Y[id]:a-c));
            double sq=0;
            for(int j=0;j<iq;j++){
                int jd=q>0?j:N;
                double Q=da*X[jd]+(which==1?a-c:0);
                double L=da*Y[jd]+(which==0?len*Y[id]:0);
                double hq=density(q,Q)*(q>0?da:1)*W[jd]*L*L;
                double db=(which==1?b-c+L:B);
                double pre=which==0?da*Y[jd]:(which==1?0:Z0+L);
                double extra=which==1?da*X[jd]:0;
                double sr=0;
                for(int l=0;l<ir;l++){
                    int ld=r>0?l:N;
                    double R=db*X[ld],Z=pre+db*Y[ld],F=extra+db*Y[ld];
                    sr+=density(r,R)*density(z,Z)*W[ld]*F*F;
                }
                sq+=hq*(r>0?db:1)*sr;
            }
            sum+=hp*sq;
        }
        if(!(sum>=0&&sum<10000))throw new Exception("range");
        long scale=100000000000000L;
        long u=(long)(sum*scale);
        Console.WriteLine("{0} {1} {2} {3} {4} {5}",p,q,r,z,which,u);
        evals+=(long)ip*iq*ir;
    }
    static void Main(string[] a){
        CultureInfo.CurrentCulture=CultureInfo.InvariantCulture;
        using(var f=new StreamReader(a[0])){
            K=int.Parse(f.ReadLine());N=int.Parse(f.ReadLine());
            D=int.Parse(f.ReadLine());G=int.Parse(f.ReadLine());
            X=new double[N+1];Y=new double[N+1];W=new double[N+1];
            for(int i=0;i<N;i++){X[i]=Read(f);Y[i]=Read(f);W[i]=Read(f);}
            X[N]=0;Y[N]=W[N]=1;
            H=new double[K+1][][];
            for(int j=1;j<=K;j++){
                H[j]=new double[96*G][];
                for(int m=0;m<96*G;m++){
                    H[j][m]=new double[D+1];
                    for(int i=0;i<=D;i++)H[j][m][i]=Read(f);
                }
            }
            if(f.ReadLine()!=null)throw new Exception("end");
        }
        foreach(var arg in a[1].Split(',')){
            V=int.Parse(arg);evals=0;
            for(int p=0;p<K;p++)for(int q=0;p+q<K;q++)
            for(int r=0;r<=q&&p+q+r<K;r++)
                for(int j=0;j<3;j++) block(p,q,r,K-p-q-r,j);
        Console.Error.WriteLine("V "+V+" nodes: "+evals);
        }
    }
}
