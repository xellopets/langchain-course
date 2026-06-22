from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
load_dotenv()

def main():
    print("Hello from langchain-course!")
    infomation="""
    "Abdul Kalam" redirects here. For the member of Uttar Pradesh legislative assembly, see Abdul Kalam (Varanasi politician).
A. P. J. Abdul Kalam

Official portrait, c. 2002
President of India
In office
25 July 2002 – 25 July 2007
Prime Minister	Atal Bihari Vajpayee
Manmohan Singh
Vice President	Krishan Kant
Bhairon Singh Shekhawat
Preceded by	K. R. Narayanan
Succeeded by	Pratibha Patil
Principal Scientific Adviser to the Government of India
In office
November 1999 – November 2001
President	K. R. Narayanan
Prime Minister	Atal Bihari Vajpayee
Preceded by	Office established
Succeeded by	Rajagopala Chidambaram
Director General of Defence Research and Development Organisation
In office
1992–1999
Preceded by	Raja Ramanna
Succeeded by	Vasudev Kalkunte Aatre
Personal details
Born	15 October 1931
Rameswaram, Madras Presidency, British India
(present day Tamil Nadu, India)
Died	27 July 2015 (aged 83)
Shillong, Meghalaya, India
Resting place	Dr. A. P. J. Abdul Kalam Memorial
Party	Independent[1]
Alma mater	
St. Joseph's College (BEng)
Madras Institute of Technology (MEng)
Profession	
Aerospace engineerauthor
Awards	List of awards and honours
Notable work(s)	
Wings of Fire
India 2020
Ignited Minds
Indomitable Spirit
Transcendence: My Spiritual Experiences with Pramukh Swamiji
Scientific career
Honours	Padma Bhushan (1981)
Padma Vibhushan (1990)
Bharat Ratna (1997)
Fields	Aerospace engineering
Institutions	
Defence Research and Development Organisation
Indian Space Research Organisation
Website	A. P. J. Abdul Kalam Centre
Signature

Avul Pakir Jainulabdeen Abdul Kalam (/ˈʌbdʊl kəˈlɑːm/ ⓘ UB-duul kə-LAHM; 15 October 1931 – 27 July 2015) was an Indian aerospace engineer and statesman who served as the president of India from 2002 to 2007.

Born and raised in a Muslim family in Rameswaram, Tamil Nadu, Kalam studied physics and aerospace engineering. He spent the next four decades as a scientist and science administrator, mainly at the Defence Research and Development Organisation (DRDO) and Indian Space Research Organisation (ISRO) and was intimately involved in India's civilian space programme and military missile development efforts. He was known as the "Missile Man of India" for his work on the development of ballistic missile and launch vehicle technology. He also played a pivotal organisational, technical, and political role in Pokhran-II nuclear tests in 1998, India's second such test after the first test in 1974.

Kalam was elected as the president of India in 2002 with the support of both the ruling Bharatiya Janata Party and the then-opposition Indian National Congress. He was widely referred to as the "People's President". He engaged in teaching, writing and public service after his presidency. He was a recipient of several awards, including the Bharat Ratna, India's highest civilian honour.

While delivering a lecture at IIM Shillong, Kalam collapsed and died from an apparent cardiac arrest on 27 July 2015, aged 83. Thousands attended the funeral ceremony held in his hometown of Rameswaram, where he was buried with full state honours. A memorial was inaugurated near his home town in 2017.

Early life and education
Avul Pakir Jainulabdeen Abdul Kalam was born on 15 October 1931 to a Tamil Muslim family in the pilgrimage center of Rameswaram on Pamban Island, Madras Presidency (now in the Indian state of Tamil Nadu).[2][3] His father, Jainulabdeen Marakayar, was a boat owner and imam of a local mosque,[4] and his mother, Ashiamma, was a housewife.[5][6] His father owned a boat that ferried Hindu pilgrims between Rameswaram and Dhanushkodi.[7][8]


Kalam's birthplace in Rameswaram, Tamil Nadu
	
This article is part of
a series about
A. P. J. Abdul Kalam
Presidency
(2002–2007)
Presidential elections 2002
Awards and honoursEponymsDeath and state funeralMemorialWorld Students' Day
Books and publications

Wings of FireIndia 2020Ignited MindsTarget 3 BillionTranscendenceIndomitable Spirit
Associated projects
Integrated Guided Missile Development ProgrammePokhran-IIProject DevilProject ValiantPolar Satellite Launch VehicleSatellite Launch VehicleSmiling Buddha
Gallery: Picture, Sound, Video
vte
Kalam was the youngest of four brothers and a sister in the family.[9][10][11] His ancestors had been wealthy Marakayar traders and landowners, with numerous properties and large tracts of land. Marakayar are a Muslim ethnic group found in coastal Tamil Nadu and Sri Lanka who claim descent from Arab traders and local women. The family business had involved trading goods and transporting passengers between the Indian mainland and the Pamban Island and to and from Sri Lanka. With the opening of the Pamban Bridge connecting Pamban Island to mainland India in 1914, the businesses failed. As a result, apart from the ancestral home, the other family fortune and properties were lost by the 1920s, and the family was poverty-stricken by the time Kalam was born. As a young boy, he delivered newspapers to support the family's meager income.[12][13][14]

In his school years, Kalam got average grades but was described by his teachers as a bright and hardworking student with a strong desire to learn. He spent hours learning Mathematics.[14] He did his schooling at Schwartz Higher Secondary School in Ramanathapuram.[15] He then graduated in Physics from St. Joseph's College, Tiruchirappalli, in 1954.[16]

Kalam moved to Madras in 1955 to study aerospace engineering at the Madras Institute of Technology.[3] While he was working on a class project, the Dean of the institution was dissatisfied with his lack of progress and threatened to revoke his scholarship unless the project was finished within the next three days. Kalam met the deadline, impressing the Dean, who later said to him, "I was putting you under stress and asking you to meet a difficult deadline."[17] Later, he narrowly missed out on his dream of becoming a fighter pilot, as he placed ninth in qualifiers, and only eight positions were available in the Indian Air Force.[18]
    """
    summary_template = """
       given the information {information} about a person I want you to create:
    1. A short summary
    2. two interesting facts about them
    """
    summary_prompt_template = PromptTemplate(
        input_variables=["information"], template=summary_template)
    llm= ChatGoogleGenerativeAI(model="gemini-2.5-flash",temperature=0)
    chain=summary_prompt_template | llm
    response=chain.invoke({"information": infomation})
    print(response.content)
if __name__ == "__main__":
    main()
