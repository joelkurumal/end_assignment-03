from django.shortcuts import render
from django.http import HttpResponse




def home(request):

    people = {
        "alex": "Alex Taylor",
        "john": "John Doe",
        "emma": "Emma Wilson"
    }

    return render(request, "home.html", {"people": people})


def resumefn(request, person):

    if person == "alex":

        resume_data = {
            "name": "Alex Taylor",
            "age": 28,
            "gender": "female",
            "email": "alex.taylor@example.com",

            # Alex's image
            "image": "male1.jpg",

            "about": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.",

            "skills": [
                "Python",
                "Django",
                "Bootstrap 5",
                "JavaScript",
                "HTML5/CSS3",
                "PostgreSQL",
                "Git",
                "REST APIs"
            ],

            "education": [
                {
                    "degree": "B.S. in Computer Science",
                    "institution": "Tech University",
                    "year": "2018 - 2022"
                },
                {
                    "degree": "Full-Stack Web Development Bootcamp",
                    "institution": "Code Academy",
                    "year": "2017"
                }
            ]
        }


    elif person == "john":

        resume_data = {
            "name": "John Doe",
            "age": 25,
            "gender": "male",
            "email": "john.doe@example.com",

            # John's image
            "image": "m2.jpg",

            "about": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur.",

            "skills": [
                "Python",
                "Django",
                "HTML",
                "CSS",
                "JavaScript",
                "MySQL",
                "Git"
            ],

            "education": [
                {
                    "degree": "B.Tech in Information Technology",
                    "institution": "ABC Engineering College",
                    "year": "2019 - 2023"
                }
            ]
        }


    elif person == "emma":

        resume_data = {
            "name": "Emma Wilson",
            "age": 24,
            "gender": "female",
            "email": "emma.wilson@example.com",

            # Emma's image
            "image": "female.jpg",

            "about": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed ut perspiciatis unde omnis iste natus error sit voluptatem accusantium doloremque laudantium.",

            "skills": [
                "HTML5",
                "CSS3",
                "JavaScript",
                "React",
                "Bootstrap",
                "Figma"
            ],

            "education": [
                {
                    "degree": "B.Sc. in Information Technology",
                    "institution": "Global University",
                    "year": "2018 - 2022"
                }
            ]
        }


    return render(request, "resume.html", {"resume": resume_data})

