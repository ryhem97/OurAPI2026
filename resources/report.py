from flask.views import MethodView
from flask_smorest import Blueprint, abort
from sqlalchemy.exc import SQLAlchemyError

from db import db
from models import ReportModel
from schema import ReportSchema, ReportUpdateSchema

blp = Blueprint("reports", "resources.report", description="Operations on reports")


@blp.route("/report/<int:report_id>")
class Report(MethodView):
    @blp.response(200, ReportSchema)
    def get(self, report_id):
        report = ReportModel.query.get_or_404(report_id)
        return report

    def delete(self, report_id):
        report = ReportModel.query.get_or_404(report_id)
        try:
            db.session.delete(report)
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            abort(500, message="An error occurred deleting the report.")
        return {"message": "Report deleted."}, 200

    @blp.arguments(ReportUpdateSchema)
    @blp.response(200, ReportSchema)
    def put(self, report_data, report_id):
        report = ReportModel.query.get_or_404(report_id)

        for key, value in report_data.items():
            setattr(report, key, value)

        try:
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            abort(500, message="An error occurred updating the report.")

        return report


@blp.route("/report")
class ReportList(MethodView):
    @blp.response(200, ReportSchema(many=True))
    def get(self):
        return ReportModel.query.all()

    @blp.arguments(ReportSchema)
    @blp.response(201, ReportSchema)
    def post(self, report_data):
        report = ReportModel(**report_data)

        try:
            db.session.add(report)
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            abort(500, message="An error occurred while inserting the report.")

        return report