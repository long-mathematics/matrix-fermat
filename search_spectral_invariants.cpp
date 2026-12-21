#include <iostream>
#include <vector>
#include <unordered_map>
#include <cmath>
#include <algorithm>
#include <cstdint>
#include <cstdlib>
using namespace std;
using I=long long;using W=__int128_t;
struct R{I t,s,A,B,x,y;W L;};
void show(W x){if(x<0){cout<<"-";x=-x;}if(x>=10)show(x/10);cout<<int(x%10);}
bool square(W h,W&root){if(h<=0)return false;root=(W)sqrtl((long double)h);while(root*root>h)--root;while((root+1)*(root+1)<=h)++root;return root*root==h;}
int main(int argc,char**argv){int n=argc>1?atoi(argv[1]):4,T=argc>2?atoi(argv[2]):40;
 if(n<2||n>5||T<2||(n==5?T>30:T>70))return 2;
 vector<pair<I,I>>rep(T*T,{-1,-1});
 for(I x=0;x<T;x++)for(I y=0;y<T;y++)if(x*x+y*y<T*T)rep[x*x+y*y]={x,y};
 vector<R>v;unordered_map<I,vector<R>>d;I maxA=0;
 for(I t=1;t<=T;t++)for(I s=1;s<t*t;s++)if(rep[s].first>=0){I a=1,b=0;for(int i=0;i<n;i++){I na=a*t+b*s,nb=a+b*t;a=na;b=nb;}R r={t,s,a,b,rep[s].first,rep[s].second,(W)b*b*s};v.push_back(r);d[a].push_back(r);maxA=max(maxA,a);}
 sort(v.begin(),v.end(),[](R a,R b){return a.A<b.A;});
 cerr<<"n="<<n<<" T="<<T<<" spectral types="<<v.size()<<"\n";
 I matches=0,triangles=0;
 for(size_t i=0;i<v.size();i++)for(size_t j=0;j<=i;j++){
 const R&a=v[i],&b=v[j];I sum=a.A+b.A;if(sum>maxA)break;
 auto it=d.find(sum);if(it==d.end())continue;
 for(const R&c:it->second){++matches;W diff=c.L-a.L-b.L;W h=4*a.L*b.L-diff*diff; if(h<=0)continue;++triangles;W root;
 if(square(h,root)){cout<<"FOUND\n";for(R r:{a,b,c})cout<<r.t<<" "<<r.s<<" "<<r.A<<" "<<r.B<<" "<<r.x<<" "<<r.y<<"\n";cout<<"dot numerator ";show(diff);cout<<" area numerator ";show(root);cout<<"\n";return 0;}
 }}
 cout<<"none; traces="<<matches<<" triangles="<<triangles<<"\n";
}
