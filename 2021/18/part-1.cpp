#include "../lib/template.cpp"

class Number {
  string raw;
  int number_value;
  Number *first_value;
  Number *second_value;

  public: 
    Number(string raw) {
      this->raw = raw;
      this->parse_raw();
    }
  private:
    void parse_raw() {
      cout << "cock" << endl;
    }
};

int main() {
  f file("18/set.txt");

  vector<Number*> numbers;

  string line;
  
  while(getline(file, line)) {
    Number *n = new Number(line);
    numbers.push_back(n);
  }

  cout << numbers.size() << endl;
}
