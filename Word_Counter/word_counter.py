

count_string = '''

December 18, 2026

Dear Hiring Manager,

I am excited to apply for the position of  Software Engineer - Digitech - Remote at Digitech Computer. I am eager to work with Digitech Computer in granting their partners real-time access to their data. I am confident that this opportunity will allow me to help you in providing your clients the information they need. I will also be glad to aid the team in developing, testing, and maintaining your applications. I hope that my education in Computer Science, as well as my previous experience working with large datasets, will serve to make me a good fit for this role and enable me to assist your team with maintaining and improving your platform.

While working on the senior capstone for my bachelor’s in computer science, I worked with my team to create a fantasy football application that made heavy use of databases, as well as machine learning (1). My main contribution to the project was to develop the middleware, allowing the team working on the front end to seamlessly access the database by calling a Python function, rather than needing to directly access the database in a manner that could reduce code readability and writability. The resulting Python code that acted as a library for the front-end team can be found at the following link (2)

During my time getting my Masters in Computer Science at The University of North Carolina at Greensboro, I have managed a complex technical project for my thesis. Creating this multimodal machine learning model for medical data required extensive attention to detail, as well as proper time management. The code used for this, which is a project regarding Multimodal Machine Learning, can be found at the following link. (Link to repo: https://github.com/Kevin-Hayes-UNCG/Combination_transformer).

I look forward to bringing my technical expertise and work ethic to Digitech Computer. Thank you for your time and consideration, and I look forward to the opportunity to discuss how my background aligns with your team's needs. 

Best Regards,
Kevin Hayes. 

https://github.com/nedavis2/Capstone_Project/tree/main
https://github.com/nedavis2/Capstone_Project/blob/main/src/team_data_fetch.py

'''



word_list = count_string.split()


word_dict = {}

for i in word_list:
    if i in word_dict:
        word_dict[i] += 1
    else:
        word_dict[i] = 1



print(sorted(((v, k) for k, v in word_dict.items()), reverse=True))