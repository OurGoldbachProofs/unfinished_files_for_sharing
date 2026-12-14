// LD71. Six-axis positive charge. Compile /checked+ /optimize+ /platform:x64.
using System;
using System.IO;

class Six71 {
    const int V=60;
    const long S=60000000;
    static int N, A, Z, SA, L;
    static int[] ncard, topcard, bits=new int[32], ends=new int[32];
    static int[] x=new int[5], ss=new int[32], ix=new int[32];
    struct Card { public int rl,rh,rs,ql,qh,qs; }
    static Card[] row;
    static int[][] zlo,zhi;
    static long[] n=new long[4], paid=new long[4], money=new long[4];
    static long[] corner=new long[32];
    static int[] Read(){
        string[] s=Console.ReadLine().Split();
        int[] a=new int[s.Length];for(int i=0;i<s.Length;i++)a[i]=int.Parse(s[i]);return a;
    }
    static long vertex(long L,long a,long b,long c,long h,long f,
                       long d0,long d1,long d2,long d3,long d4,long d5) {
        // Sum min(R_lower,Q_lower) at all vertices, by min(r,q)=q+min(0,r-q).
        long tot=32*d0+16*(d1+d2+d3+d4+d5);
        long t0=L-d0,t1=a-d1,t2=b-d2,t3=c-d3,t4=h-d4,t5=f-d5;
        corner[0]=t0;
        for(int i=0;i<2;i++){
            if(i==1)corner[0]=t0+t5;
            corner[1]=corner[0]+t1;
            corner[2]=corner[0]+t2;
            corner[3]=corner[1]+t2;
            for(int j=0;j<4;j++){
                long v=corner[j],w=v+t3;
                tot+=Math.Min(0,v)+Math.Min(0,w)+Math.Min(0,v+t4)+Math.Min(0,w+t4);
            }
        }
        return Math.Min(500000L,Math.Max(0L,tot/(32*V)));
    }
    static void One(int rem,long den0){
        n[0]++;
        long a=S,b=S,c=0,d=0,e=0,f=0,g=0;
        long l=29797500,u=29797500,v=0,w=0,y=0,z=0,t=0;
        for(int j=1;j<32;j++){
            int tag=ss[j]>N/2?topcard[rem]:ix[ends[j]];
            Card p=row[(tag*6+bits[j])*L+ss[j]];
            a+=p.rl;b+=p.rh;l+=p.ql;u+=p.qh;
            if((j&1)!=0){c+=p.rs;v+=p.qs;}
            if((j&2)!=0){d+=p.rs;w+=p.qs;}
            if((j&4)!=0){e+=p.rs;y+=p.qs;}
            if((j&8)!=0){f+=p.rs;z+=p.qs;}
            if((j&16)!=0){g+=p.rs;t+=p.qs;}
        }
        if(a+b+c+d+e+f+g<0){a=-b;c=-c;d=-d;e=-e;f=-f;g=-g;}
        if(2*a+c+d+e+f+g<=0)return;
        int pairs=0;
        for(int j=1;j<5&&x[j]<A;j++){
            for(int i=0;i<j;i++){
                int id=x[i]*A+x[j];
                int[] lo=zlo[id],hi=zhi[id];
                if(hi[0]==0)continue;
                int all=31-(1<<i)-(1<<j);
                pairs++;
                for(int s=all;;s=(s-1)&all){
                    int k=ss[s];
                    if(k<=Z){
                        if((bits[s]&1)==0){l+=lo[k+bits[s]];u+=hi[k];}
                        else {l-=hi[k];u-=lo[k+bits[s]];}
                    }
                    if(s==0)break;
                }
            }
        }
        if(pairs>0)n[1]++;
        if(l+u+v+w+y+z+t<0){l=-u;v=-v;w=-w;y=-y;z=-z;t=-t;}
        if(2*l+v+w+y+z+t<=0)return;
        long M=vertex(a,c,d,e,f,g,l,v,w,y,z,t);
        if(M<=0)return;
        long den=den0*(2*rem-5);
        long v0=64000L*N*M*M/den;
        paid[0]++; money[0]+=v0;
        if(pairs>0){paid[1]++;money[1]+=v0;}
        if(x[2]>=A){paid[2]++;money[2]+=v0;}
        if(5*(x[0]+x[1]+x[2])>=N){paid[3]++;money[3]+=v0;}
    }
    static void Walk(int j,int start,int rem,long den,int run){
        int left=1<<j;
        int max=(rem-6)/(6-j);
        for(int k=start;k<=max;k++){
            int reps=(j>0&&k==start)?run+1:1;
            x[j]=k;ix[j]=ncard[k];
            long next=den*(2*k+1)*reps;
            for(int s=0;s<left;s++)ss[s+left]=ss[s]+k;
            if(j==4)One(rem-k,next);else Walk(j+1,k,rem-k,next,reps);
        }
    }
    public static void Main(){
        var line=Read(); N=line[0];A=N/8;Z=(N+15)/16;L=N+1;SA=line[1];
        ncard=Read();topcard=Read();
        row=new Card[6*SA*L];
        for(int id=0;id<SA;id++)for(int j=1;j<=5;j++)for(int k=0;k+j<=N;k++){
            var s=Read();int ix=(id*6+j)*L+k;
            row[ix]=new Card {rl=s[0],rh=s[1],rs=s[2],ql=s[3],qh=s[4],qs=s[5]};
        }
        zlo=new int[A*A][];zhi=new int[A*A][];
        for(int i=1;i<A;i++)for(int j=i;j<A;j++){
            int id=i*A+j;zlo[id]=Read();zhi[id]=Read();
        }
        for(int j=1;j<32;j++){bits[j]=bits[j/2]+j%2;ends[j]=j==1?0:ends[j/2]+1;}
        Walk(0,1,N,1,0);
        Console.WriteLine("{0} {1}",n[0],n[1]);
        for(int j=0;j<4;j++)Console.WriteLine("{0} {1}",paid[j],money[j]);
    }
}