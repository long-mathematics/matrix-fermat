#include <iostream>
#include <unordered_map>
#include <vector>
#include <array>
#include <cstdint>
#include <limits>
#include <cstdlib>
#include <algorithm>
#include <omp.h>
using namespace std;
using I=int64_t;
struct M{I a,b,c;};
struct Key{I a,b,c;bool operator==(const Key&v)const{return a==v.a&&b==v.b&&c==v.c;}};
struct H{size_t operator()(const Key&k)const{
 uint64_t z=uint64_t(k.a)*0x9e3779b97f4a7c15ULL ^ uint64_t(k.b)*0x85ebca77c2b2ae63ULL ^ uint64_t(k.c)*0xc2b2ae3d27d4eb4fULL;
 z^=z>>33;z*=0xff51afd7ed558ccdULL;z^=z>>33;return z;
}};
Key power(M m,int n){ // symmetric powers commute with m
 I a=1,b=0,c=1;while(n--){I a1=a*m.a+b*m.b,b1=a*m.b+b*m.c,c1=b*m.b+c*m.c;a=a1;b=b1;c=c1;}return {a,b,c};}
void print(M a){cout<<a.a<<" "<<a.b<<" "<<a.c<<"\n";}
int main(int argc,char**argv){int n=argc>1?atoi(argv[1]):4,h=argc>2?atoi(argv[2]):35;
 bool noncommuting_only=argc>3 && atoi(argv[3])!=0;
 if(n<1||h<1||h>1000)return 2;
 __int128 bound=1;for(int i=0;i<n;i++){bound*=2LL*h;if(bound>std::numeric_limits<I>::max()/2)return 2;}
 vector<pair<M,Key>>v;unordered_map<Key,M,H>dict;
 I maxa=0,maxc=0;
 for(I a=1;a<=h;a++)for(I c=1;c<=h;c++)for(I b=0;b<=h&&b*b<a*c;b++){
 M m{a,b,c};auto k=power(m,n);v.push_back({m,k});dict[k]=m;maxa=max(maxa,k.a);maxc=max(maxc,k.c);}
 cerr<<"n="<<n<<" H="<<h<<" representatives="<<v.size()<<"\n";
 sort(v.begin(),v.end(),[](auto&x,auto&y){return x.second.a<y.second.a;});
 // precompute modular restrictions on diagonal sums (low bits)
 constexpr int MOD=512;vector<unsigned char>ok(MOD*MOD);
 for(auto [m,k]:v)ok[(k.a%MOD)*MOD+(k.c%MOD)]=1;
 int found=0;uint64_t tested=0;
 #pragma omp parallel for schedule(dynamic,16) reduction(+:tested)
 for(I i=0;i<(I)v.size();i++){
 auto [a,x]=v[i];
 for(I j=0;j<=i;j++){
 auto [b,y]=v[j];I aa=x.a+y.a,cc=x.c+y.c;
 if(aa>maxa)break;
 if(cc>maxc||!ok[(aa%MOD)*MOD+(cc%MOD)])continue;
 for(I sign:{1,-1}){
 if(sign==-1&&b.b==0)continue;
 if(noncommuting_only && (a.a-a.c)*sign*b.b==(b.a-b.c)*a.b)continue;
 ++tested;I bb=x.b+sign*y.b;
 auto it=dict.find({aa,abs(bb),cc});
 if(it!=dict.end()){
 #pragma omp critical
 {if(!found){cout<<"solution\n";print(a);print({b.a,sign*b.b,b.c});M z=it->second;z.b=bb<0?-z.b:z.b;print(z);cout<<"noncommuting="<<((a.a-a.c)*sign*b.b!=(b.a-b.c)*a.b)<<"\n";found=1;}}
 }
 }
 }
 }
 cout<<"tested="<<tested<<" found="<<found<<"\n";
}
