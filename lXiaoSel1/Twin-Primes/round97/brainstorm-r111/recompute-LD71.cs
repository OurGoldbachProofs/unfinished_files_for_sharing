// Independent R111 N=200 checker; checked x64 arithmetic. Input is pairs
// of outward integer endpoints for symmetric f and b primitive only.
using System;
class CheckR111 {
    const long U=1000000000L, V=60*U;
    const int N=200;
    static int[] marks={0,0,0,0,0,98,289,621,395,893};
    static int mark(int i){ return (i<0 || i>=50)?0:marks[i/5]; }
    static long[] read(){
        string[] s=Console.ReadLine().Split();
        return new long[]{long.Parse(s[0]),long.Parse(s[1])};
    }
    struct Line {
        public long left,right,slope;
        public Line(int size,long a,long b,long mid){
            // a,b upper; mid lower. Chord deficit <= twice midpoint deficit.
            if(a+b<2*mid)throw new Exception("chord");
            long sign=(size%2==0?1L:-1L);
            slope=sign*(60/size)*(b-a);
            left=sign>0?60*(2*mid-b):-60*a;
            right=sign>0?60*a:-60*(2*mid-b);
        }
    }
    static Line[] R=new Line[6*201], Q=new Line[401*6*201];
    static long[] zl=new long[25*25*17],zh=new long[25*25*17];
    static int[] omega=new int[32], top=new int[32], last=new int[32], sub=new int[32];
    static int[] x=new int[5], sums=new int[32];
    static long[] dr=new long[5],dq=new long[5],rr=new long[32],qq=new long[32];
    static long cells,hits,payment,ties,paidTies,lCross,rCross,zPresent;
    static long q(int z,int rate){
        return (517L*Math.Max(0,50-z)+(1728L-rate)*Math.Max(0,100-z))*(U/400000);
    }
    static void setup(){
        for(int s=1;s<32;s++){
            int pos=0;
            for(int i=0;i<5;i++)if((s&(1<<i))!=0){omega[s]++;pos=i;}
            top[s]=pos;
            int t=s&(s-1);
            sub[s]=t;
            for(int i=0;i<5;i++)if((s^t)==(1<<i))last[s]=i;
        }
        long[][] rv=new long[401][];
        for(int k=0;k<=400;k++)rv[k]=read();
        for(int j=1;j<=5;j++)for(int k=0;k+j<=N;k++){
            int id=j*201+k;
            R[id]=new Line(j,rv[2*k][1],rv[2*k+2*j][1],rv[2*k+j][0]);
            for(int tag=0;tag<=400;tag++){
                // The leading member of a subset carrying a mark is determined
                // by its largest bin. Complement contains coordinate six.
                int first=0,sixMin=0,sixMax=0;
                if(tag<=200) first=mark(tag);
                else{
                    sixMin=999;
                    for(int w=tag-205;w<tag-200;w++){
                        sixMin=Math.Min(sixMin,mark(w));
                        sixMax=Math.Max(sixMax,mark(w));
                    }
                }
                long a=q(2*k,first)+q(400-2*k,sixMin);
                long b=q(2*k+2*j,first)+q(400-2*k-2*j,sixMin);
                long mid=q(2*k+j,first)+q(400-2*k-j,sixMax);
                Q[id+1206*tag]=new Line(j,a,b,mid);
            }
        }
        for(int i=1;i<25;i++)for(int j=i;j<25;j++)for(int c=0;c<17;c++){
            int p=(25*i+j)*17+c;
            long[] z=read();
            zl[p]=z[0];zh[p]=z[1];
        }
    }
    static void box(){
        cells++;
        long den=1;
        int tie=1, rem=N;
        for(int j=0;j<5;j++){
            rem-=x[j];
            den*=2*x[j]+1;
            if(j==4 || x[j]!=x[j+1]){
                int st=j;
                while(st>0 && x[st-1]==x[j])st--;
                for(int a=2;a<=j-st+1;a++)tie*=a;
            }
            dq[j]=0;dr[j]=0;
        }
        if(rem-5<x[4]+1) throw new Exception("bad last");
        den*=tie*(2*rem-5);
        if(tie>1)ties++;
        long al=V,ah=V,bl=V/8000*3973,bh=bl;
        for(int m=1;m<32;m++){
            int k=sums[m]=sums[sub[m]]+x[last[m]];
            int j=omega[m];
            int tag=k<50?x[top[m]]:(k+j>150?200+rem:0);
            if(k<=100 && k+j>104)lCross++;
            if(k+j>150 && rem>5 && mark(rem-5)!=mark(rem-1))rCross++;
            Line r=R[j*201+k], q0=Q[1206*tag+j*201+k];
            al+=r.left;ah+=r.right;
            bl+=q0.left;bh+=q0.right;
            for(int t=m;t!=0;t=sub[t]){
                dr[last[t]]+=r.slope;
                dq[last[t]]+=q0.slope;
            }
        }
        bool active=false;
        for(int i=0;i<4;i++)for(int j=i+1;j<5;j++){
            if(x[j]>=25)continue;
            int id=(25*x[i]+x[j])*17;
            if(zh[id]==0) continue;
            active=true;
            int rest=31^(1<<i)^(1<<j);
            for(int mask=0;mask<32;mask++)if((mask&rest)==mask){
                int u=sums[mask];
                if(u>=13)continue;
                long low=zl[id+u+omega[mask]],high=zh[id+u];
                if(omega[mask]%2==0){bl+=low;bh+=high;}
                else{bl-=high;bh-=low;}
            }
        }
        if(active)zPresent++;
        long sa=al+ah,sb=bl+bh;
        for(int j=0;j<5;j++){sa+=dr[j];sb+=dq[j];}
        if(sa<0){al=-ah;for(int j=0;j<5;j++)dr[j]*=-1;}
        if(sb<0){bl=-bh;for(int j=0;j<5;j++)dq[j]*=-1;}
        rr[0]=al;qq[0]=bl;
        long acc=Math.Min(al,bl);
        for(int j=1;j<32;j++){
            rr[j]=rr[sub[j]]+dr[last[j]];
            qq[j]=qq[sub[j]]+dq[last[j]];
            acc+=Math.Min(rr[j],qq[j]);
        }
        if(acc<=0)return;
        long M=Math.Min(500000L,acc/(32L*60*1000));
        if(M==0)return;
        long paid=64000L*N*M*M/den;
        hits++;payment+=paid;
        if(tie>1)paidTies+=paid;
    }
    static void Main(){
        setup();
        for(int a=1;a<=194/6;a++)
        for(int b=a;b<=(194-a)/5;b++)
        for(int c=b;c<=(194-a-b)/4;c++)
        for(int d=c;d<=(194-a-b-c)/3;d++)
        for(int e=d;e<=(194-a-b-c-d)/2;e++){
            x[0]=a;x[1]=b;x[2]=c;x[3]=d;x[4]=e;
            box();
        }
        Console.WriteLine("{0} {1} {2}",cells,hits,payment);
        Console.WriteLine("ties {0} paidTies {1} Rcross {2} QtopTagChange {3} possibleZ {4}",ties,paidTies,lCross,rCross,zPresent);
    }
}
