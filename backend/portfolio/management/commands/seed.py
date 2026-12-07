from django.core.management.base import BaseCommand
from portfolio.models import Project, TeamRole, Tool

PROJECTS = [
 ("25 MW Solar MMS & DC/AC", "Devi Koat, Rajasthan", "25", "Completed", "MMS & DC/AC work", "Mahek Solar / Adani Solar"),
 ("25 MW Solar MMS & AC/DC", "Shayambar, Jaisalmer, Rajasthan", "25", "Completed", "MMS & AC/DC work", "Mahek Solar / Adani Solar"),
 ("7 MW Solar MMS & DC/AC & IDT", "Kodwa, Chhattisgarh", "7", "Completed", "MMS, DC/AC & IDT full work", "Sumya Solar / SVR"),
 ("6.5 MW Solar MMS & AC/DC & ITR", "Chhattisgarh", "6.5", "Completed", "MMS, AC/DC & ITR work", "Sumya Solar / SVR"),
 ("8 MW Solar MMS & AC/DC & IDTE", "Chhattisgarh", "8", "In Progress", "MMS, AC/DC & IDTE work", "Sumya Solar / Variate"),
 ("6.5 MW Solar MMS & AC/DC & IDTE", "Sangaon, Maharashtra", "6.5", "Completed", "MMS, AC/DC & IDTE work", "Sumya Solar City / Insolar"),
 ("13.5 MW Solar MMS & AC/DC & IDTE", "Sangaon, Maharashtra", "13.5", "Completed", "MMS, AC/DC & IDTE work", "Sumya Solar City / Insolar"),
 ("10 MW Solar MMS & AC/DC & IDTE", "Berla, Chhattisgarh", "10", "In Progress", "MMS, AC/DC & IDTE work", "Future Renewables / KV Electricals"),
 ("3 MW Solar Piling & MMS", "Mall, Telangana", "3", "In Progress", "Piling, casting, MMS, AC/DC & IDTE", "Manjunath Construction / SLNKO"),
 ("2 MW Solar Piling & MMS", "Pallapalli, Telangana", "2", "In Progress", "Piling, casting, MMS, AC/DC & IDTE", "Manjunath Construction / SLNKO"),
 ("2 MW Solar Piling & MMS", "Bodhan, Telangana", "2", "In Progress", "Piling, casting, MMS, AC/DC & IDTE", "Manjunath Construction / SLNKO"),
 ("3 MW Solar Piling & MMS", "Ghumka, Rajnandgaon, Chhattisgarh", "3", "Charged & Handed Over", "Piling, casting, MMS, AC/DC & IDTE", "Variate Solar"),
 ("4 MW Solar Piling & MMS", "Kosmi Chhura, Raipur, Chhattisgarh", "4", "Charged & Handed Over", "Piling, casting, MMS, AC/DC & IDTE", "Variate Solar"),
 ("12.5 MW Solar AC/DC & IDTE", "Patewa, Rajnandgaon, Chhattisgarh", "12.5", "In Progress", "AC/DC & IDTE work", "Samrat Solar / SRV Solar"),
 ("4 MW Civil & Electrical Works", "Khairagarh Dapka, Chhattisgarh", "4", "Civil & Electrical", "Total civil & electrical works", "Sadbhav Renewable"),
]
TEAM = [("Project Manager",1),("Site Engineer",2),("Welder",2),("Electrician",2),("Technical",2),("Fitter (EL)",3),("Assistant Fitter",2),("Assistant Technical",2),("Helper",28)]
TOOLS = [("Welding machine","2"),("Winch machine","2"),("Gripping machine (10–30 mm)","2"),("Cutter machine","2"),("Hammering machine","2"),("Drilling machine","1"),("Head drilling machine","2"),("Level","2"),("Measuring tape","5"),("Digital multimeter","1"),("Multimeter","1")]
class Command(BaseCommand):
    help = "Load the company profile's project, team and tool records."
    def handle(self, *args, **options):
        for title, location, mw, status, work, client in PROJECTS:
            Project.objects.update_or_create(title=title, location=location, defaults={"capacity_mw":mw,"status":status,"work_done":work,"client":client,"is_seed":True,"is_approved":True})
        for order, (role,count) in enumerate(TEAM): TeamRole.objects.update_or_create(role=role, defaults={"count":count,"order":order})
        for order, (name,quantity) in enumerate(TOOLS): Tool.objects.update_or_create(name=name, defaults={"quantity":quantity,"order":order})
        self.stdout.write(self.style.SUCCESS("Seeded 15 reported projects, 44 team roles and 11 tools."))
