#include <stdio.h>
int main(){
    char alpha;
    printf("Enter the alphabet:");
    scanf("%c", &alpha);
    if (alpha=='a'||alpha=='e'|| alpha=='i'|| alpha=='o'||alpha=='u')
    printf("Vowel\n");
    else
    printf("Consonant\n");
    return 0;
}