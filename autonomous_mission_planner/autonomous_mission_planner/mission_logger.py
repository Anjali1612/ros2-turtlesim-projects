import json


class MissionLogger:

    def save_report(self, report):

        with open("mission_report.json", "w") as file:

            json.dump(
                report,
                file,
                indent=4
            )