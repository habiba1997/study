package com.test;

public class test {

    class user implements Comparable<user> {
        public int innt;
        public String  t;

        @Override
        public int compareTo(user o) {
            return o.innt - this.innt;
        }
    }
    public static void main(String[] args) {

    }
}
