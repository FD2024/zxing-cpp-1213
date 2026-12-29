#include "ReadBarcode.h"
#include "ImageLoader.h"
#include <iostream>
using namespace ZXing;
int main(){
 std::string path;
 while(std::getline(std::cin,path)){
  Test::ImageLoader::clearCache();
  const auto& img=Test::ImageLoader::load(path);
  using F=BarcodeFormat;
  for(int factor:{2,3}){
   auto opts=ReaderOptions().formats(F::EAN13|F::EAN8|F::UPCA|F::UPCE).tryDownscale(true).downscaleFactor(factor);
   std::cout<<factor;
   for(auto& b:ReadBarcodes(img,opts)){
    std::cout<<"\t"<<b.text();
    for(auto p:b.position()) std::cout<<" "<<p.x<<" "<<p.y;
   }
   std::cout<<"\n";
  }
 }
}
