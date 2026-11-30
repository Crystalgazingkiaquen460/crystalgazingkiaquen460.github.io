#include <map>
#include <deque>
#include <iostream>
#include <cassert>
#include <algorithm>
struct Order { int id, qty; };
struct Book {
 std::map<int,std::deque<Order>> asks;
 std::map<int,std::deque<Order>,std::greater<int>> bids;
 int traded=0;
 template<class Opposite,class Own> void match(Opposite& opposite,Own& own,int id,int price,int qty,bool buy){
  while(qty>0 && !opposite.empty()){
   auto it=opposite.begin(); if(buy ? it->first>price : it->first<price) break;
   auto& q=it->second; int fill=std::min(qty,q.front().qty);
   qty-=fill; q.front().qty-=fill; traded+=fill;
   if(q.front().qty==0) q.pop_front(); if(q.empty()) opposite.erase(it);
  }
  if(qty>0) own[price].push_back({id,qty});
 }
 void add(int id,int price,int qty,bool buy){if(buy) match(asks,bids,id,price,qty,true);else match(bids,asks,id,price,qty,false);}
};
int main(){Book b;b.add(1,100,5,false);b.add(2,100,4,false);b.add(3,101,6,true);assert(b.traded==6);assert(b.asks.at(100).front().id==2);assert(b.asks.at(100).front().qty==3);std::cout<<"Matched "<<b.traded<<" units\n";}
