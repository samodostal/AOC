#include "../lib/template.cpp"
#include <cctype>
#include <string>

string sum(string s1, string s2) { return "[" + s1 + "," + s2 + "]"; }

string get_num(string s) {
  string output = "";
  for (int i = 0; i < s.size(); i++) {
    if (isdigit(s[i])) {
      output += s[i];
    } else {
      break;
    }
  }
  return output;
}

vector<string> get_nearest_num(string s) {
  string output = "";
  string index = "-1";
  for (int i = 0; i < s.size(); i++) {
    if (isdigit(s[i])) {
      if (index == "-1") {
        index = to_string(i);
      }
      output += get_num(s.substr(i));
      break;
    }
  }
  return {output, index};
}

string sum_explode(string s) {
  /* cout << s << endl; */
  stack<int> st;
  string output = s;

  int left_num_index = -1;

  for (int i = 0; i < s.size(); i++) {
    if (s[i] == '[') {
      st.push(1);
    } else if (s[i] == ']') {
      st.pop();
    } else {
      if (isdigit(s[i]) && !isdigit(s[i - 1])) {
        left_num_index = i;
      }
    }
    if (st.size() == 5) { // maybe this should be >= 5
      string rest = s.substr(i + 1);
      string maybe_num_first = get_num(rest);
      if (maybe_num_first.size() < 1)
        continue;

      rest = rest.substr(maybe_num_first.size() + 1);
      string maybe_num_second = get_num(rest);
      if (maybe_num_second.size() < 1)
        continue;

      int num_first = stoi(maybe_num_first);
      int num_second = stoi(maybe_num_second);

      /* cout << "num_first: " << num_first << endl; */
      /* cout << "num_second: " << num_second << endl; */

      string sm_rest = rest.substr(maybe_num_second.size());
      vector<string> nearest_num = get_nearest_num(sm_rest);
      string maybe_num_right = nearest_num[0];
      string maybe_num_right_index = nearest_num[1];

      if (maybe_num_right.size() >= 1) {
        int num_right = stoi(maybe_num_right);
        int num_right_index = i + maybe_num_first.size() + 1 +
                              maybe_num_second.size() + 1 +
                              stoi(maybe_num_right_index);

        num_right += num_second;

        string temp = output.substr(0, num_right_index);
        temp += to_string(num_right);
        temp += output.substr(num_right_index + maybe_num_right.size());
        output = temp;

        /* cout << "num_right: " << num_right << endl; */
      }

      int num_left = 0;

      if (left_num_index != -1) {
        num_left = stoi(get_num(s.substr(left_num_index)));
        num_left += num_first;

        cout << "num_left: " << num_left << endl;
        cout << "num_first: " << num_first << endl;

        string temp = output.substr(0, left_num_index);
        temp += to_string(num_left);
        cout << temp << endl;
        cout << output.substr(left_num_index + to_string(num_left).size()) << endl;
        temp += output.substr(left_num_index + 1);
        cout << temp << endl;
        output = temp;
      }

      string temp = output.substr(0, i + to_string(num_left).size() - 1);

      cout << temp << endl;

      temp += "0";
      temp +=
          output.substr(i + to_string(num_left).size() - 1 +
                        maybe_num_first.size() + maybe_num_second.size() + 3);

      output = temp;

      break;
    }
  }

  return output;
}

string sum_split(string s) {
  string output = "";
  for (int i = 0; i < s.size(); i++) {
    string maybe_num = get_num(s.substr(i));
    if (maybe_num == "")
      continue;

    int num = stoi(maybe_num);
    if (num > 9) {
      output += s.substr(0, i);

      output += "[";
      output += to_string(num / 2);
      output += ",";
      output += to_string(int(ceil((float)num / 2)));
      output += "]";

      output += s.substr(i + maybe_num.size());

      break;
    }
  }

  return output == "" ? s : output;
}

string reduce(string s) {
  string output = s;
  while (true) {
    string after_explode = sum_explode(output);
    if (after_explode != output) {
      output = after_explode;
      continue;
    }

    string after_split = sum_split(output);
    if (after_split != output) {
      output = after_split;
      continue;
    }

    break;
  }
  return output;
}

int main() {
  f file("18/set.txt");

  string line;
  vector<string> lines;

  while (getline(file, line)) {
    lines.push_back(line);
  }

  string final_sum = lines[0];

  /* for(int i = 1; i < lines.size(); i++) { */
  /*   /1* cout << "---" << endl; *1/ */
  /*   /1* cout << final_sum << endl; *1/ */
  /*   /1* cout << lines[i] << endl; *1/ */
  /*   /1* cout << "---" << endl; *1/ */
  /*   string sum_before_reduction = sum(final_sum, lines[i]); */
  /*   /1* cout << sum_before_reduction << endl; *1/ */
  /*   string sum_after_reduction = reduce(sum_before_reduction); */
  /*   /1* cout << sum_after_reduction << endl << endl; *1/ */
  /*   final_sum = sum_after_reduction; */
  /* } */

  /* cout << final_sum << endl; */

  string res = sum("[[[[6,6],[6,6]],[[6,0],[6,7]]],[[[7,7],[8,9]],[8,[8,1]]]]", "[2,9]");
  cout << res << endl;

  res = sum_explode(res);
  cout << res << endl;

  res = sum_explode(res);
  cout << res << endl;

  res = sum_explode(res);
  cout << res << endl;

  res = sum_explode(res);
  cout << res << endl;

  res = sum_explode(res);
  cout << res << endl;

  res = sum_explode(res);
  cout << res << endl;

  res = sum_explode(res);
  cout << res << endl;
  /* cout << "\nResult:\n" << final_sum << endl; */

  /* cout << result << endl; */

  /* string sum = lines[0]; */

  /* for(int i = 1; i < lines.size(); i++) { */
  /*   sum = "[" + sum + "," + lines[i] + "]"; */

  /*   sum = sum_explode(sum); */
  /*   return 0; */
  /*   sum = sum_split(sum); */
  /* } */
  /* cout << sum << endl; */
}
