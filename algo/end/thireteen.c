#include<stdio.h>

int cache[3000] = {0};
int is_cache[3000] = {0};

int f(int n){
    if (is_cache[n] == 0) {
        if(n==0) {
            cache[n] = 1;
        }
        else {
            int sum=0;
            for(int i=0;i<n;i++)
                sum+=f(i);
            cache[n] = sum%13;
        }
        is_cache[n] = 1;
    }
    return cache[n];
}

int main(){
char ans[]="rgjgmbuyhbfcx";
for(int i=0;i<13;i++) {
    printf("%d/13\n", i);
    ans[i] ^= f(13+i*i*i);
}
puts(ans);
}
