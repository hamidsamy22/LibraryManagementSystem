from database.db_connection import create_tables
from models.member import Member
from services.member_service import MemberService

create_tables()

service = MemberService()

# Add member
member = Member(None, "Ahmed", "01012345678", "ahmed@gmail.com")

service.add_member(member)

# Display all members
members = service.get_all_members()

for member in members:
    print(member.display_info())
    print("-------------------")
