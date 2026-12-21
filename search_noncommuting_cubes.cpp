#include <iostream>
#include <unordered_map>
#include <vector>
#include <array>
#include <cstdint>
using namespace std;
struct M {int a,b,c;};
struct H {size_t operator()(const array<int,3>& k)const{return ((uint64_t)k[0]*0x9e3779b1)^((uint64_t)k[1]*0x85ebca77)^((uint64_t)k[2]*0xc2b2ae3d);}};
array<int,3> cube(M m){int a=m.a,b=m.b,c=m.c;return {a*a*a+b*b*(2*a+c),b*(a*a+a*c+c*c+b*b),c*c*c+b*b*(a+2*c)};}
void print(M m){cout<<m.a<<" "<<m.b<<" "<<m.c<<"\n";}
int main(int argc,char**argv){int n=argc>1?atoi(argv[1]):30;vector<pair<M,array<int,3>>> v;unordered_map<array<int,3>,M,H> h;
for(int a=1;a<=n;a++)for(int b=1;b<=n;b++)for(int c=1;c<=n;c++)if(a*c>b*b){M m{a,b,c};auto x=cube(m);v.push_back({m,x});h[x]=m;}
cerr<<v.size()<<" matrices\n";
for(size_t i=0;i<v.size();i++)for(size_t j=0;j<i;j++){auto [a,x]=v[i]; auto [b,y]=v[j];if((a.a-a.c)*b.b==(b.a-b.c)*a.b)continue;
auto it=h.find({x[0]+y[0],x[1]+y[1],x[2]+y[2]});if(it!=h.end()){print(a);print(b);print(it->second);return 0;}}
cout<<"none through "<<n<<"\n";}
