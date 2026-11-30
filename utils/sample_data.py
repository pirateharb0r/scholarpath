
"""Sample opportunity data for ScholarPath.

All opportunities below are fictional and created for demonstration purposes only.
They are clearly labeled as sample data and should never be presented as verified
real opportunities. Deadlines are set in the future relative to November 29, 2026.
"""

from datetime import date


SAMPLE_OPPORTUNITIES = [
    {
        'title': 'Global STEM Scholarship Program [SAMPLE DATA]',
        'description': (
            'The Global STEM Scholarship Program supports outstanding students '
            'pursuing degrees in science, technology, engineering, and mathematics. '
            'This merit-based scholarship aims to reduce financial barriers for '
            'students demonstrating academic excellence and leadership potential '
            'in STEM fields. Recipients join a global network of scholars and '
            'gain access to mentorship opportunities with industry leaders.'
        ),
        'category': 'scholarship',
        'eligible_grades': '11-college',
        'country': 'International',
        'deadline': date(2027, 3, 15),
        'benefits': (
            'Full tuition coverage up to $50,000 per year; '
            'Annual stipend of $10,000 for living expenses; '
            'Mentorship pairing with STEM professionals; '
            'Access to exclusive internship network; '
            'Leadership development workshops'
        ),
        'requirements': (
            'Minimum GPA of 3.7 on 4.0 scale; '
            'Enrolled or accepted in accredited STEM degree program; '
            'Two academic references; '
            'Personal statement (500 words) describing STEM goals; '
            'Demonstrated leadership in extracurricular activities'
        ),
        'official_link': '',
        'is_featured': True
    },
    {
        'title': 'Women in Technology Leadership Award [SAMPLE DATA]',
        'description': (
            'This scholarship recognizes and supports women pursuing undergraduate '
            'and graduate degrees in computer science, information technology, '
            'and related technical fields. The program aims to increase gender '
            'diversity in technology leadership roles.'
        ),
        'category': 'scholarship',
        'eligible_grades': '12-college',
        'country': 'USA',
        'deadline': date(2027, 4, 1),
        'benefits': (
            'Scholarship award of $15,000; '
            'Attendance at annual Women in Tech Summit (travel covered); '
            'One-year mentorship with senior female technologist; '
            'Priority consideration for partner company internships'
        ),
        'requirements': (
            'Identify as female; '
            'Minimum GPA of 3.5; '
            'Major in CS, IT, or related field; '
            'Essay on overcoming barriers in technology (800 words); '
            'Resume highlighting technical projects'
        ),
        'official_link': '',
        'is_featured': True
    },
    {
        'title': 'International Mathematics Olympiad Training Camp [SAMPLE DATA]',
        'description': (
            'Intensive summer training camp for high school students preparing '
            'for the International Mathematical Olympiad. Led by former IMO '
            'medalists and university mathematics professors. Covers advanced '
            'topics in algebra, geometry, number theory, and combinatorics.'
        ),
        'category': 'competition',
        'eligible_grades': '9-12',
        'country': 'International',
        'deadline': date(2027, 5, 1),
        'benefits': (
            'Full room and board for 4-week residential program; '
            'Daily problem-solving sessions with expert instructors; '
            'Mock IMO examinations with detailed feedback; '
            'Certificate of completion; '
            'Networking with top math students globally'
        ),
        'requirements': (
            'Strong performance in national math competitions; '
            'Recommendation from mathematics teacher; '
            'Solution to qualifying problem set; '
            'Age under 20 as of July 1, 2027'
        ),
        'official_link': '',
        'is_featured': False
    },
    {
        'title': 'National Youth Science Fair [SAMPLE DATA]',
        'description': (
            'Premier science research competition for high school students in the '
            'United States. Students present original research projects in any '
            'scientific discipline. Winners advance to international competition '
            'and receive scholarship awards.'
        ),
        'category': 'competition',
        'eligible_grades': '9-11',
        'country': 'USA',
        'deadline': date(2027, 2, 15),
        'benefits': (
            'Grand prize: $50,000 scholarship; '
            'Category awards: $5,000-$25,000; '
            'All-expenses-paid trip to International Science Fair; '
            'Research publication opportunities; '
            'College recruitment exposure'
        ),
        'requirements': (
            'Original scientific research project; '
            'Completed during current academic year; '
            'Project display board and research paper; '
            'School or institutional sponsorship; '
            'Safety compliance documentation'
        ),
        'official_link': '',
        'is_featured': False
    },
    {
        'title': 'Japan-United States Student Exchange Program [SAMPLE DATA]',
        'description': (
            'Semester-long cultural and academic exchange program placing '
            'American high school students with host families in Japan. '
            'Participants attend local Japanese high schools, study Japanese '
            'language, and engage in cultural activities. Program includes '
            'pre-departure orientation and post-return debriefing.'
        ),
        'category': 'exchange',
        'eligible_grades': '10-12',
        'country': 'Japan',
        'deadline': date(2027, 1, 31),
        'benefits': (
            'Full tuition at Japanese host school; '
            'Host family accommodation and meals; '
            'Monthly stipend for personal expenses; '
            'Round-trip international airfare; '
            'Japanese language instruction; '
            'Cultural excursion program'
        ),
        'requirements': (
            'U.S. citizen or permanent resident; '
            'Age 15-18 at time of departure; '
            'Minimum 2.5 GPA; '
            'No prior Japanese language required; '
            'Medical clearance; '
            'Two teacher recommendations'
        ),
        'official_link': '',
        'is_featured': True
    },
    {
        'title': 'Erasmus+ European Study Abroad Program [SAMPLE DATA]',
        'description': (
            'European Union funded program enabling university students to '
            'study at partner institutions across Europe for one semester or '
            'full academic year. Covers 33 program countries. Includes '
            'language preparation, academic credit transfer, and cultural '
            'integration activities.'
        ),
        'category': 'exchange',
        'eligible_grades': 'college',
        'country': 'Europe',
        'deadline': date(2027, 6, 1),
        'benefits': (
            'Tuition waiver at host university; '
            'Monthly grant of 500-600 EUR (varies by country); '
            'Travel allowance; '
            'Language course funding; '
            'Automatic academic credit recognition (ECTS)'
        ),
        'requirements': (
            'Enrolled at Erasmus+ partner institution; '
            'Completed at least one year of university study; '
            'Language proficiency for host country (or English-taught programs); '
            'Learning agreement approved by home and host institutions'
        ),
        'official_link': '',
        'is_featured': False
    },
    {
        'title': 'MIT LaunchX Entrepreneurship Summer Program [SAMPLE DATA]',
        'description': (
            'Four-week intensive summer program at MIT teaching high school '
            'students how to build a real startup. Students work in teams to '
            'identify problems, develop solutions, create business models, '
            'and pitch to investors. Taught by MIT faculty and successful '
            'entrepreneurs.'
        ),
        'category': 'summer',
        'eligible_grades': '10-12',
        'country': 'USA',
        'deadline': date(2027, 3, 1),
        'benefits': (
            'Hands-on startup building experience; '
            'Mentorship from MIT alumni founders; '
            'Access to MIT campus facilities; '
            'Demo Day presentation to investors; '
            'Certificate from MIT; '
            'Alumni network of 5000+ former participants'
        ),
        'requirements': (
            'Current high school student (grades 10-12); '
            'Strong interest in entrepreneurship; '
            'Application essay and video pitch; '
            'Teacher/counselor recommendation; '
            'Application fee (financial aid available)'
        ),
        'official_link': '',
        'is_featured': True
    },
    {
        'title': 'Stanford Pre-Collegiate Summer Institutes [SAMPLE DATA]',
        'description': (
            'Residential academic enrichment program offering intensive '
            'single-subject courses taught by Stanford instructors. Courses '
            'span computer science, engineering, mathematics, humanities, '
            'and sciences. Designed for academically talented high school '
            'students seeking college-level challenge.'
        ),
        'category': 'summer',
        'eligible_grades': '11-12',
        'country': 'USA',
        'deadline': date(2027, 4, 15),
        'benefits': (
            'Stanford campus residential experience; '
            'College-level coursework in small classes; '
            'Access to Stanford libraries and facilities; '
            'College admissions workshops; '
            'Official Stanford transcript available; '
            'Peer community of high-achieving students'
        ),
        'requirements': (
            'Grades 11-12 at time of application; '
            'Strong academic record; '
            'Standardized test scores (if available); '
            'Personal essays; '
            'Two academic recommendations; '
            'Application fee'
        ),
        'official_link': '',
        'is_featured': False
    },
    {
        'title': 'Google IT Support Professional Certificate [SAMPLE DATA]',
        'description': (
            'Self-paced online certificate program developed by Google to '
            'prepare learners for entry-level IT support roles. Covers '
            'troubleshooting, customer service, networking, operating systems, '
            'system administration, and security. No prior experience required. '
            'Recognized by major employers including Google, Walmart, and Bank of America.'
        ),
        'category': 'course',
        'eligible_grades': '12-college',
        'country': 'Online',
        'deadline': date(2027, 12, 31),
        'benefits': (
            'Industry-recognized certificate from Google; '
            'Job-ready skills in 3-6 months (part-time); '
            'Direct connection to hiring employers; '
            'ACE credit recommendation (12 college credits); '
            'Coursera platform with flexible schedule; '
            'Financial aid available'
        ),
        'requirements': (
            'No prerequisites; '
            'Internet access and computer; '
            'Commitment to complete ~100 hours of coursework; '
            'English proficiency (subtitles available in multiple languages)'
        ),
        'official_link': '',
        'is_featured': True
    },
    {
        'title': 'Harvard CS50 Introduction to Computer Science [SAMPLE DATA]',
        'description': (
            "Harvard University's flagship introduction to computer science "
            'and programming, available free online. Covers algorithms, data '
            'structures, abstraction, encapsulation, resource management, '
            'security, software engineering, and web development. Languages '
            'include C, Python, SQL, JavaScript, CSS, and HTML.'
        ),
        'category': 'course',
        'eligible_grades': '11-college',
        'country': 'Online',
        'deadline': date(2027, 12, 31),
        'benefits': (
            'Free access to all course materials; '
            'Verified certificate available for fee; '
            'Harvard credential; '
            'Comprehensive CS foundation; '
            'Large global learning community; '
            'Problem sets with automated grading'
        ),
        'requirements': (
            'No programming experience required; '
            'Basic computer literacy; '
            'Time commitment of 10-20 hours per week for 11 weeks; '
            'Access to computer for programming assignments'
        ),
        'official_link': '',
        'is_featured': False
    },
    {
        'title': 'Rhodes Scholarship for Global Leaders [SAMPLE DATA]',
        'description': (
            "One of the world's most prestigious international scholarship "
            'programs, enabling exceptional students from around the world '
            'to pursue graduate study at the University of Oxford. Seeks '
            'young leaders of outstanding intellect, character, leadership, '
            'and commitment to service.'
        ),
        'category': 'scholarship',
        'eligible_grades': 'college',
        'country': 'International',
        'deadline': date(2027, 10, 1),
        'benefits': (
            'Full tuition and college fees at Oxford; '
            'Annual stipend of ~18,000 GBP; '
            'Health insurance; '
            'Travel to/from Oxford; '
            'Access to Rhodes Scholar community and events'
        ),
        'requirements': (
            'Age 18-24 at time of application; '
            'Completed undergraduate degree with high distinction; '
            'Citizenship of eligible country; '
            'Academic excellence; '
            'Demonstrated leadership and service; '
            'Five to eight references; '
            'Personal statement and academic proposal'
        ),
        'official_link': '',
        'is_featured': False
    },
    {
        'title': 'DAAD Research Internships in Science and Engineering [SAMPLE DATA]',
        'description': (
            'German Academic Exchange Service (DAAD) program offering '
            'undergraduate students from North America the opportunity to '
            'conduct research at German universities and research institutes. '
            'Fields include biology, chemistry, physics, earth sciences, '
            'and engineering. Includes German language course.'
        ),
        'category': 'summer',
        'eligible_grades': 'college',
        'country': 'Germany',
        'deadline': date(2027, 1, 31),
        'benefits': (
            'Monthly scholarship of 934 EUR; '
            'Travel allowance; '
            'Health insurance; '
            'German language course (in-person or online); '
            'Research placement at top German institution; '
            'Cultural program and networking events'
        ),
        'requirements': (
            'Enrolled at North American university; '
            'Sophomore or junior standing; '
            'Major in natural sciences or engineering; '
            'Minimum GPA of 3.0; '
            'No German language required; '
            'Strong academic references'
        ),
        'official_link': '',
        'is_featured': False
    }
]
