from marshmallow import Schema, fields


class PlainReportSchema(Schema):
    id = fields.Int(dump_only=True)
    title = fields.Str(required=True)
    type = fields.Str(required=True)


class PlainStudentSchema(Schema):
    id = fields.Int(dump_only=True)
    fname = fields.Str(required=True)
    lname = fields.Str(required=True)


class ReportSchema(PlainReportSchema):
    student_id = fields.Int(required=True, load_only=True)
    student = fields.Nested(PlainStudentSchema(), dump_only=True)


class ReportUpdateSchema(Schema):
    title = fields.Str()
    type = fields.Str()


class StudentSchema(PlainStudentSchema):
    reports = fields.List(fields.Nested(PlainReportSchema()), dump_only=True)