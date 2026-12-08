#include <iostream>
#include <fstream>
#include <sstream>
#include <vector>
#include <string>
#include <map>  // For std::map
#include <cmath>
#include <algorithm> 
struct Atom {
    int id;
    int mol;
    int type;
    double mass;
    double q;
    double x;
    double y;
    double z;
};
struct bon {
    double x; 
    double y;
    double z; 
};

void period(double &x, double len) {
 x -= len * round(x / len);
} 
double P2(double x){
  return 0.5*(3*x*x-1) ; 
}

double lenv(double x,double y, double z){
  return std::sqrt(x*x+y*y+z*z)  ;
}
int main(int argc, char *argv[] ) {
    std::ifstream file(argv[1]);
    if (!file.is_open()) {
        std::cerr << "Error opening file!" << std::endl;
        return 1;
    }
    std::ofstream outFile("vector_length.txt");
    
    std::string line;
    int timestep = -1;
    int numberOfAtoms = 0;
    double boxlen[3];
    std::vector<double> boxBounds(6, 0.0);
    std::map<int,std::vector<Atom>> atoms;  // Map to store atoms grouped by timestep
    while (std::getline(file, line)) {
        std::istringstream iss(line);
        std::string item;
        iss >> item;

        if (item == "ITEM:") {
            iss >> item;
            if (item == "TIMESTEP") {
                std::getline(file, line);
            } else if (item == "NUMBER") {
                std::getline(file, line);
                numberOfAtoms = std::stoi(line);
            } else if (item == "BOX") {
                for (int i = 0; i < 3; ++i) {
                    std::getline(file, line);
                    std::istringstream iss_bounds(line);
                    iss_bounds >> boxBounds[2 * i] >> boxBounds[2 * i + 1];
                    boxlen[i] = boxBounds[2 * i + 1]- boxBounds[2 * i];  
                }
            } else if (item == "ATOMS") {
                  std::vector<Atom> Atoml; 
                while (std::getline(file, line)) {
                    if (line.find("ITEM:") == 0) {
                       std::istringstream newIss(line);
                       newIss >> item >> item;
                       timestep++;
           //     std::cout<<timestep<<std::endl;
                       break; 
                    }
                Atom atom;
                    std::istringstream iss_atom(line);
                    iss_atom >> atom.id >> atom.mol >> atom.type >> atom.mass >> atom.q >> atom.x >> atom.y >> atom.z;
                Atoml.push_back(atom);  // Store the atom list under the current timestep
                }
                atoms[timestep]=Atoml;  // Store the atom list under the current timestep
            }
        }
    }
    
    std::vector<std::vector<bon>> bons0(timestep+1); 
    std::vector<std::vector<bon>> bons(timestep+1); 
    //std::vector<std::vector<std::vector<bon>>> bons(timestep+1); 
    std::cout<<boxlen[0]<<std::endl;
    std::vector<bon> Ree; 
    std::vector<bon> trans; 
    std::vector<int> chains; 
    int i,j,k; 
    double x0,y0,z0,id0,mol0=0;
    double xn,yn,zn; 
    double dx,dy,dz;
    double dx1,dy1,dz1;
 //   double nchain=std::stoi(argv[2]);
    int num;
    double dt = 0.0005*std::stoi(argv[2]);  
    double len1,len2;
    double fb = std::stof(argv[3]);  
    int crite = (1/fb); 
    double ku[timestep+1];  
    int len0=0; 
    int ll;
    int yy;
    double avg_chain=0; 
    double avg_Ree=0; 
    bon rbb; 
    rbb.x=0; rbb.y=0; rbb.z=0;
    int nchains;
    int firstat;  
    for(i=0;i<=timestep;i++) { 
       bons[i].clear(); 
       mol0=-1; 
       nchains=0; 
       len0 =0; 
       chains.clear(); 
       for (j=0;j<numberOfAtoms;j++) {
         std::cout<<"Frame "<<i<<" Atom "<<j<<" L "<<len0<<std::endl;
           const Atom &a1 = atoms[i][j];
          if (a1.type == 2 || a1.type == 3 ) { 
           // std::cout<<"Frame "<<i<<" Atom "<<j<<" L "<<len0<<std::endl;

            if (a1.type == 2 && len0 < crite) {
               len0 = 0; 
               trans.clear();
               mol0=a1.mol; x0=a1.x; y0=a1.y; z0=a1.z;
            } 

         // if( (a1.type == 3)) {
          // if( a1.type == 2 || len0 == crite|| a1.mol != mol0) {
           if( len0 == crite || a1.mol != mol0 ) {
               nchains++;
               chains.push_back(len0); 
               Ree.push_back(rbb);
               bons[i].insert(bons[i].end(), trans.begin(), trans.end());
               rbb.x=0; rbb.y=0; rbb.z=0;  
               x0=a1.x; y0=a1.y; z0=a1.z; id0=a1.id; mol0=a1.mol; 
               xn=x0; yn=y0; zn=z0; len0=0; ll=0;  trans.clear();  
           }else{
               if (a1.mol==mol0){
                   len0++;  
                   bon bb; 
                   dx = a1.x-x0; 
                   dy = a1.y-y0; 
                   dz = a1.z-z0;
                   period(dx, boxlen[0]); 
                   period(dy, boxlen[1]);  
                   period(dz, boxlen[2]); 
                   bb.x= dx; bb.y=dy; bb.z=dz; 
                   rbb.x+=dx; rbb.y+=dy; rbb.z+=dz; 
                   trans.push_back(bb);
          //         std::cout<<a1.mol<<std::endl; 
                   x0 = a1.x; 
                   y0 = a1.y; 
                   z0 = a1.z;
     //           std::cout<<bons0[i].size()<<" "<<len0<<std::endl; 

               /* if(len0>=3) {
                   
                 //  for(ll=yy;ll<len0-2;ll++){
                     dx1=dy1=dz1=0; 
                     for(k=0;k<3;k++)  {
                       dx1 += bons0[i][ll+k].x; 
                       dy1 += bons0[i][ll+k].y; 
                       dz1 += bons0[i][ll+k].z; 
                     }    
                     bon cc; 
                     cc.x=dx1; cc.y=dy1; cc.z=dz1; 
                     bons0[i].push_back(cc); 
                 //  } 
                   ll++; 
                }*/
              // std::cout<<"MIN0206 "<<ll<<std::endl; 
              }
          }
        }
     //  }
    }
    }
    chains.push_back(len0);
    int m,n;
    for(n=1;n<chains.size();n++){
       avg_chain += double(chains[n])/(chains.size()-1); 
    } 
    std::cout <<len0<<" "<<avg_chain<<" "<<nchains<<std::endl; 

    for(m=1;m<Ree.size();m++){
       avg_Ree += Ree[m].x*Ree[m].x + Ree[m].y*Ree[m].y + Ree[m].z*Ree[m].z; 
    }
    avg_Ree/=(Ree.size()-1); 
    std::cout<<"Kuhn length "<<avg_Ree/avg_chain<<std::endl;
   // int kubead = std::round(avg_Ree/avg_chain); 
    int kubead = 3;//std::round(avg_Ree/avg_chain); 
    std::cout<<kubead<<std::endl;
    std::cout<<bons[0][0].x<<" "<<bons[1][0].x<<std::endl; 
    int nun=0; 
 //   int Nc = std::stoi(argv[3])-1; 
    for(i=0;i<=timestep;i++) { 
    double sum=0; 
    int kt ;
    double rx,ry,rz;
    double rx1,ry1,rz1;
    double dotproduct =0; 
    int nc; 
    int count=0; 
    int posi ;
       for(k=0;k<=timestep-i;k++){
            posi =0; 
         // for(num=0;num<avg_chain-kubead+1;num++) { 
            for(nc=0;nc<nchains;nc++) {  
           posi += chains[nc];
          for(num=0;num<chains[nc+1]-kubead+1;num++) { 
             rx=ry=rz=rx1=ry1=rz1=0;  //initialize 
             for(kt=0;kt<kubead;kt++)  {
                 rx += bons[k][posi+num+kt].x;
                 ry += bons[k][posi+num+kt].y;
                 rz += bons[k][posi+num+kt].z;
                 rx1 += bons[i+k][posi+num+kt].x;
                 ry1 += bons[i+k][posi+num+kt].y;
                 rz1 += bons[i+k][posi+num+kt].z;
                 //rx += bons[k][num+nc*chains[nc]+kt].x;
                // ry += bons[k][num+nc*chains[nc]+kt].y;
                 //rz += bons[k][num+nc*chains[nc]+kt].z;
                // rx1 += bons[i+k][num+nc*chains[nc]+kt].x;
                 //ry1 += bons[i+k][num+nc*chains[nc]+kt].y;
                // rz1 += bons[i+k][num+nc*chains[nc]+kt].z;
             }
             count++; 
             len1 = lenv(rx,ry,rz); 
             len2 = lenv(rx1,ry1,rz1); 
             dotproduct = rx*rx1 + ry*ry1 + rz*rz1;  
         //    len1 = lenv(bons[k][num].x,bons[k][num].y,bons[k][num].z); 
         //    len2 = lenv(bons[i+k][num].x,bons[i+k][num].y,bons[i+k][num].z); 
      //       std::cout<<(bons[k][num].x*bons[i+k][num].x+bons[k][num].y*bons[i+k][num].y+bons[k][num].z*bons[i+k][num].z) <<std::endl; 
            // std::cout<<P2((bons[k][num].x*bons[i+k][num].x+bons[k][num].y*bons[i+k][num].y+bons[k][num].z*bons[i+k][num].z)/len1/len2)<<std::endl; 
            // sum += P2((bons[k][num].x*bons[i+k][num].x+bons[k][num].y*bons[i+k][num].y+bons[k][num].z*bons[i+k][num].z)/len1/len2) ; 
             sum += P2((dotproduct)/len1/len2); 
           }
           //posi += chains[nc];
          }
       }
     // ku[i]=sum/(timestep-i+1)/(chains[nc+1]-kubead+1)/nchains; //bons[i].size(); 
      ku[i]=sum/count; //bons[i].size(); 
      outFile<<i*dt<<"\t"<<ku[i]/ku[0]<<std::endl;
    }
      outFile.close();
 
    file.close();
}
