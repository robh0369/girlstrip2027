using System; using System.IO;
public static class Music {
 const int SR=44100; static double[] L,R,SL,SR_; static Random rnd=new Random(7);
 static double F(int m){return 440*Math.Pow(2,(m-69)/12.0);}
 static void Add(int i,double l,double r,double send){ if(i<0||i>=L.Length)return; L[i]+=l;R[i]+=r;SL[i]+=l*send;SR_[i]+=r*send; }
 static void Kick(double t,double g){int s=(int)(t*SR);double ph=0;for(int i=0;i<SR*0.32;i++){double x=i/(double)SR;double f=48+120*Math.Exp(-x*38);ph+=f/SR;double v=Math.Sin(2*Math.PI*ph)*Math.Exp(-x*9)*g;if(i<60)v+=0.25*g*(rnd.NextDouble()-0.5);Add(s+i,v,v,0);}}
 static void Noise(double t,double len,double dec,double g,double hp,double pan,double send){int s=(int)(t*SR);double lp=0;for(int i=0;i<SR*len;i++){double x=i/(double)SR;double n=rnd.NextDouble()*2-1;lp+=(n-lp)*hp;double v=(n-lp)*Math.Exp(-x*dec)*g;Add(s+i,v*(1-pan),v*(1+pan),send);}}
 static void Clap(double t,double g){for(int k=0;k<3;k++)Noise(t+k*0.011,0.05,70,g*0.6,0.35,0,0.2);Noise(t+0.03,0.2,20,g,0.35,0,0.35);}
 static double Saw(double p){p-=Math.Floor(p);return 2*p-1;}
 static void Bass(double t,int m,double len,double g){int s=(int)(t*SR);double f=F(m),lp=0,lp2=0;for(int i=0;i<SR*len;i++){double x=i/(double)SR;double v=0.6*Saw(f*x)+0.5*Math.Sin(2*Math.PI*f*x);double c=0.03+0.16*Math.Exp(-x*14);lp+=(v-lp)*c;lp2+=(lp-lp2)*c;double e=Math.Min(1,x*300)*Math.Min(1,(len-x)*60);Add(s+i,lp2*e*g,lp2*e*g,0);}}
 static void Chord(double t,int[] ms,double len,double g,double bright,double duck,double send){int s=(int)(t*SR);foreach(int m in ms)for(int d=-1;d<=1;d++){double f=F(m)*(1+d*0.0045),lp=0,lp2=0,ph0=rnd.NextDouble();for(int i=0;i<SR*len;i++){double x=i/(double)SR;double v=Saw(ph0+f*x);double c=bright*(0.35+0.65*Math.Exp(-x*5));lp+=(v-lp)*c;lp2+=(lp-lp2)*c;double e=Math.Min(1,x*120)*Math.Min(1,(len-x)*12);if(duck>0){double b=(x%duck)/duck;e*=0.25+0.75*Math.Min(1,b*1.9);}double a=lp2*e*g;Add(s+i,a*(1-d*0.6),a*(1+d*0.6),send);}}}
 static void Bell(double t,int m,double g,double pan,double dec,double send){int s=(int)(t*SR);double f=F(m);for(int i=0;i<SR*2.2;i++){double x=i/(double)SR;double v=(Math.Sin(2*Math.PI*f*x)+0.45*Math.Sin(2*Math.PI*f*3.01*x)*Math.Exp(-x*6)+0.2*Math.Sin(2*Math.PI*f*5.4*x)*Math.Exp(-x*14))*Math.Exp(-x*dec)*g*Math.Min(1,x*500);Add(s+i,v*(1-pan),v*(1+pan),send);}}
 static void Riser(double t,double len,double g){int s=(int)(t*SR);double lp=0;for(int i=0;i<SR*len;i++){double x=i/(double)(SR*len);double n=rnd.NextDouble()*2-1;lp+=(n-lp)*(0.03+0.5*x*x);double v=lp*x*x*g;Add(s+i,v*(1-0.3*Math.Sin(x*20)),v*(1+0.3*Math.Sin(x*20)),0.3);}}
 static void Crash(double t,double g){Noise(t,1.8,2.6,g,0.6,0.1,0.5);}
 static int[][] CH={new[]{53,60,64,69},new[]{55,59,62,67},new[]{52,59,62,67},new[]{57,60,64,67}}; static int[] RT={41,43,40,45};
 static void Glam(double t0,int beats,int start,bool bell,double g){double b=0.5;for(int k=0;k<beats;k++){double t=t0+k*b;int c=(start+k/4)%4;Kick(t,0.85);if(k%2==1)Clap(t,0.34*g);Noise(t+0.25,0.09,45,0.2*g,0.75,0.15,0.05);Noise(t+0.125,0.03,120,0.08*g,0.8,-0.3,0);Noise(t+0.375,0.03,120,0.08*g,0.8,-0.3,0);
   Bass(t,RT[c],0.22,0.62);Bass(t+0.25,RT[c]+12,0.2,0.55); if(k%4==0)Chord(t,CH[c],Math.Min(4,beats-k)*b,0.052*g,0.2,b,0.25);
   if(k%4==1||k%4==2){Chord(t+0.25,Up(CH[c]),0.16,0.06*g,0.4,0,0.4);}
   if(bell){int[] a=Up(CH[c]);int[] p={0,2,3,1};Bell(t,a[p[k%4]]+12,0.075,k%2==0?0.35:-0.35,5,0.5);Bell(t+0.25,a[p[(k+2)%4]]+12,0.055,k%2==0?-0.35:0.35,6,0.5);}}}
 static int[] Up(int[] a){int[] r=new int[a.Length];for(int i=0;i<a.Length;i++)r[i]=a[i]+12;return r;}
 public static void Make(string path){double T=52.5;int n=(int)(T*SR);L=new double[n];R=new double[n];SL=new double[n];SR_=new double[n];
  // 0-6 intro: filtered pad and claps building, hit on BOSTON at 4
  Chord(0,CH[0],2,0.05,0.06,0.5,0.4);Chord(2,CH[1],2,0.05,0.1,0.5,0.4);for(int k=0;k<8;k++){Kick(k*0.5,0.45);Noise(k*0.5+0.25,0.06,60,0.1,0.75,0.2,0);}
  Riser(2.4,2.1,0.4);Kick(4,0.45);for(int k=0;k<6;k++)Clap(3+k*0.25,0.1+0.04*k);Crash(4.5,0.34);Glam(4.5,3,3,true,1);
  Crash(6,0.22);Glam(6,14,0,true,0.95); // Thu 6-13 ; falls away
  Bell(13,69,0.08,0,1.5,0.9);Bell(13.5,68,0.08,0,1.5,0.9);
  // Salem 14-23: music box in A harmonic minor, heartbeat
  int[][] S={new[]{45,52,57,60},new[]{41,53,57,60},new[]{38,53,57,62},new[]{40,52,56,59}};
  int[] mel={81,84,88,84,81,80,81,76, 77,81,84,81,77,76,77,72, 74,77,81,86,84,83,81,80, 76,80,83,86,84,83,80,76};
  for(int c=0;c<4;c++)Chord(14+c*2,S[c],2.1,0.045,0.05,0,0.6);
  for(int k=0;k<32;k++)Bell(14+k*0.25,mel[k],0.1,k%2==0?0.3:-0.3,3,0.8);
  for(int c=0;c<8;c++){Kick(14+c,0.6);Kick(14.22+c,0.38);}
  Riser(21,2,0.6);for(int k=0;k<8;k++)Clap(22+k*0.125,0.08+0.03*k);
  Crash(23,0.34);Glam(23,14,0,true,1.05); // Newbury 23-30
  Crash(30,0.3);Glam(30,16,1,false,1.2);for(int k=0;k<32;k++){int[] a=Up(CH[(1+k/8)%4]);int[] p={0,1,2,3,2,1,3,2};Chord(30+k*0.25,new[]{a[p[k%8]]},0.13,0.10,0.5,0,0.35);} // bars 30-38
  // Sunday 38-45: softer
  for(int c=0;c<4;c++){double t=38+c*2;double len=c==3?1:2;Chord(t,CH[c],len,0.05,0.11,0.5,0.4);Bell(t,CH[c][3]+12,0.07,0.2,2.5,0.7);Bell(t+0.75,CH[c][2]+12,0.06,-0.2,2.5,0.7);}
  for(int k=0;k<14;k++){Kick(38+k*0.5,0.5);if(k%2==1)Clap(38+k*0.5,0.12);int c=(k/4)%4;Bass(38+k*0.5,RT[c],0.3,0.45);Noise(38.25+k*0.5,0.05,70,0.08,0.75,0.2,0);}
  Riser(43.5,1.5,0.45);Crash(45,0.34);Glam(45,10,0,true,1.1);Kick(50,0.9);Crash(50,0.35);Chord(50,new[]{53,60,64,69,76},2.4,0.06,0.25,0,0.6);Bell(50,88,0.12,0.2,1.8,0.8);Bell(50.12,93,0.1,-0.2,1.8,0.8);Bass(50,41,1.4,0.6);
  // reverb
  int[] cd={1557,1617,1491,1422,1277,1356};for(int ch=0;ch<2;ch++){double[] inp=ch==0?SL:SR_;double[] o=ch==0?L:R;double[] wet=new double[n];foreach(int d0 in cd){int d=d0+ch*23;double[] buf=new double[d];double lp=0;int p=0;for(int i=0;i<n;i++){double y=buf[p];lp+=(y-lp)*0.6;buf[p]=inp[i]+lp*0.84;wet[i]+=y;p=(p+1)%d;}}
   foreach(int d0 in new[]{225,556,441}){double[] buf=new double[d0+ch*11];int p=0;for(int i=0;i<n;i++){double bo=buf[p];double y=-wet[i]+bo;buf[p]=wet[i]+bo*0.5;wet[i]=y;p=(p+1)%buf.Length;}}for(int i=0;i<n;i++)o[i]+=wet[i]*0.13;}
  double mx=0;for(int i=0;i<n;i++){L[i]=Math.Tanh(L[i]*0.95);R[i]=Math.Tanh(R[i]*0.95);mx=Math.Max(mx,Math.Max(Math.Abs(L[i]),Math.Abs(R[i])));}
  using(BinaryWriter w=new BinaryWriter(File.Create(path))){int by=n*4;w.Write(new[]{'R','I','F','F'});w.Write(36+by);w.Write(new[]{'W','A','V','E','f','m','t',' '});w.Write(16);w.Write((short)1);w.Write((short)2);w.Write(SR);w.Write(SR*4);w.Write((short)4);w.Write((short)16);w.Write(new[]{'d','a','t','a'});w.Write(by);
   for(int i=0;i<n;i++){double f=Math.Min(1,(T-i/(double)SR)/1.0)*0.9/mx;w.Write((short)(L[i]*f*32767));w.Write((short)(R[i]*f*32767));}}
  Console.WriteLine("ok peak "+mx);}
}
