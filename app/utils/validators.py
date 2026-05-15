class Validators:

    @staticmethod
    def validate_option(option):

        if not option:
            return False

        return len(option.strip()) > 0