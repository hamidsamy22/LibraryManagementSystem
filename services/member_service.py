from database.db_connection import get_connection
from models.member import Member


class MemberService:

    # Add a new member
    def add_member(self, member):
        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                INSERT INTO members (name, phone, email)
                VALUES (?, ?, ?)
                """,
                (member.get_name(), member.get_phone(), member.get_email()),
            )

            connection.commit()
            print("Member added successfully!")

        except Exception as e:
            connection.rollback()
            print(f"Error adding member: {e}")

        finally:
            connection.close()

    # Get all members
    def get_all_members(self):
        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("SELECT * FROM members")
            rows = cursor.fetchall()

            members = []

            for row in rows:
                member = Member(row[0], row[1], row[2], row[3])
                members.append(member)

            return members

        except Exception as e:
            print(f"Error retrieving members: {e}")
            return []

        finally:
            connection.close()

    # Update member information
    def update_member(self, member):
        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                UPDATE members
                SET name = ?, phone = ?, email = ?
                WHERE member_id = ?
                """,
                (
                    member.get_name(),
                    member.get_phone(),
                    member.get_email(),
                    member.get_member_id(),
                ),
            )

            connection.commit()

            if cursor.rowcount:
                print("Member updated successfully!")
            else:
                print("Member not found!")

        except Exception as e:
            connection.rollback()
            print(f"Error updating member: {e}")

        finally:
            connection.close()

    # Delete a member
    def delete_member(self, member_id):
        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("DELETE FROM members WHERE member_id = ?", (member_id,))

            connection.commit()

            if cursor.rowcount:
                print("Member deleted successfully!")
            else:
                print("Member not found!")

        except Exception as e:
            connection.rollback()
            print(f"Error deleting member: {e}")

        finally:
            connection.close()

    # Search for a member by ID
    def search_member(self, member_id):
        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("SELECT * FROM members WHERE member_id = ?", (member_id,))

            row = cursor.fetchone()

            if row:
                return Member(row[0], row[1], row[2], row[3])

            return None

        except Exception as e:
            print(f"Error searching for member: {e}")
            return None

        finally:
            connection.close()

    def get_total_members(self):
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM members")
        result = cursor.fetchone()[0]

        connection.close()
        return result
