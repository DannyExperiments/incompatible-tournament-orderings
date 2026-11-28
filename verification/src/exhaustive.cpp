#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
using namespace std;
int main() {
  constexpr int n=11;
  // Explicit arc table, independent of the reversal formula used in verify.py.
  constexpr int out[n][7]={{2,3,5,7,8,10,-1},{0,2,4,6,8,9,-1},{4,5,7,9,10,-1,-1},
    {1,2,5,6,8,-1,-1},{0,3,6,7,9,-1,-1},{1,4,7,8,10,-1,-1},{0,2,5,7,8,9,10},
    {1,3,8,10,-1,-1,-1},{2,4,10,-1,-1,-1,-1},{0,3,5,7,8,10,-1},{1,3,4,-1,-1,-1,-1}};
  bool arc[n][n]={};
  for(int a=0;a<n;++a) for(int b:out[a]) if(b>=0) arc[a][b]=true;
  for(int a=0;a<n;++a) for(int b=a+1;b<n;++b) if(arc[a][b]==arc[b][a]) return 1;
  array<int,n> p={0,1,2,3,4,5,6,7,8,9,10};
  constexpr array<int,n> expected={0,2,10,3,1,4,6,9,5,7,8};
  uint64_t seen=0; int survivors=0;
  do {
    ++seen; bool keep=true;
    for(int i=0;i<n && keep;++i) for(int j=i+1;j<n && keep;++j) if(arc[p[j]][p[i]])
      for(int k=j+1;k<n;++k) if(arc[p[k]][p[i]] && arc[p[k]][p[j]]) {keep=false;break;}
    if(keep) {
      ++survivors;
      if(p!=expected) return 2;
    }
  } while(next_permutation(p.begin(),p.end()));
  cout << seen << " permutations; " << survivors << " triangle-free backedge order.\n";
  return seen==39916800 && survivors==1 ? 0 : 3;
}
