#include <map>
#include <chrono>
#include <deque>
#include <vector>
#include <set>
#include <functional>
#include <algorithm>
#include <stdexcept>
#include <cassert>
#include <iostream>
struct Order { int id, price, qty; };
struct Trade { int maker, taker, price, qty; };
class Book {
    std::map<int,std::deque<Order>,std::greater<int>> bids;
    std::map<int,std::deque<Order>> asks;
    std::set<int> seen;
    template<class Opposite> void match(Order& o, Opposite& opposite, bool buy, std::vector<Trade>& trades) {
        while(o.qty && !opposite.empty()) {
            auto level=opposite.begin();
            if(buy ? o.price<level->first : o.price>level->first) break;
            auto& q=level->second; auto& maker=q.front(); int qty=std::min(o.qty,maker.qty);
            trades.push_back({maker.id,o.id,maker.price,qty}); o.qty-=qty; maker.qty-=qty;
            if(!maker.qty) q.pop_front();
            if(q.empty()) opposite.erase(level);
        }
    }
    template<class Side> bool remove(Side& side,int id) {
        for(auto it=side.begin();it!=side.end();++it) {
            auto& q=it->second;
            auto o=std::find_if(q.begin(),q.end(),[id](const Order& x){return x.id==id;});
            if(o!=q.end()){q.erase(o); if(q.empty())side.erase(it); return true;}
        } return false;
    }
public:
    std::vector<Trade> submit(Order o,bool buy) {
        if(o.price<=0||o.qty<=0||!seen.insert(o.id).second)throw std::invalid_argument("invalid order");
        std::vector<Trade> trades;
        if(buy){match(o,asks,true,trades);if(o.qty)bids[o.price].push_back(o);}
        else{match(o,bids,false,trades);if(o.qty)asks[o.price].push_back(o);}
        return trades;
    }
    bool cancel(int id){return remove(bids,id)||remove(asks,id);}
};
int main(){
    Book b; b.submit({1,101,5},false); b.submit({2,101,8},false); b.submit({3,100,2},false);
    auto t=b.submit({4,101,9},true);
    assert(t.size()==3 && t[0].maker==3 && t[1].maker==1 && t[2].maker==2 && t[2].qty==2);
    assert(b.cancel(2)); assert(!b.cancel(2));
    b.submit({5,99,4},true); auto u=b.submit({6,98,6},false); assert(u.size()==1 && u[0].price==99 && u[0].qty==4);
    bool rejected=false;try{b.submit({5,99,1},true);}catch(const std::invalid_argument&){rejected=true;}assert(rejected);
    Book bench; auto start=std::chrono::steady_clock::now();
    for(int i=0;i<50000;++i){bench.submit({2*i+1,100,1},false); auto fills=bench.submit({2*i+2,100,1},true); assert(fills.size()==1);}
    auto elapsed=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
    std::cout<<"100000 submissions in "<<elapsed<<" seconds (single-thread synthetic workload)\n";
    std::cout<<"Matching, FIFO, partial fills, cancellation and duplicate-ID checks passed\n";
}
