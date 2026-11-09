import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.Arrays;
import java.util.StringTokenizer;

public class WeirdGreedyAss {
    public static void main(String [] args) throws IOException {
        BufferedReader kb=new BufferedReader(new InputStreamReader(System.in));
        StringTokenizer line=new StringTokenizer(kb.readLine());
        int n=Integer.parseInt(line.nextToken());
        line=new StringTokenizer(kb.readLine());
        int[] numbers=new int[n];
        for(int a=0;a<n;a++){
            numbers[a]=Integer.parseInt(line.nextToken());
        }
        if(n==1) {
            System.out.println(0);
            return;
        }
        long total=0;
        for(int a=1;a<n;a+=2){
            if(a==n-1){
                if(numbers[a]>=numbers[a-1])
                    total+=numbers[a]-numbers[a-1]+1;
            }
            else if(numbers[a]>=numbers[a-1]||numbers[a]>=numbers[a+1])
                total+=numbers[a]-Math.min(numbers[a-1],numbers[a+1])+1;
        }
        long total2=0;
        for(int a=0;a<n;a+=2){
            if(a==0){
                if(numbers[a]>=numbers[a+1])
                    total2+=numbers[a]-numbers[a+1]+1;
            }
            else if(a==n-1){
                if(numbers[a]>=numbers[a-1])
                    total2+=numbers[a]-numbers[a-1]+1;
            }
            else if(numbers[a]>=numbers[a-1]||numbers[a]>=numbers[a+1])
                total2+=numbers[a]-Math.min(numbers[a-1],numbers[a+1])+1;
        }
        System.out.println(Math.min(total,total2));
    }
}
