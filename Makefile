export DAY := $(word 2,$(MAKECMDGOALS))

day:
	@mkdir "solutions/$$DAY"
	@cp solutions/0/sol.py "solutions/$$DAY/sol.py"
	@touch "solutions/$$DAY/in"

$(DAY): ;
