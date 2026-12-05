from flask import jsonify


class NotFoundError(Exception):
    """Equivalent of NoSuchElementException -> HTTP 404."""


class BadRequestError(Exception):
    """Equivalent of IllegalArgumentException / validation failure -> HTTP 400."""


def register_error_handlers(app):
    @app.errorhandler(NotFoundError)
    def not_found(ex):
        return jsonify(message=str(ex)), 404

    @app.errorhandler(BadRequestError)
    def bad_request(ex):
        return jsonify(message=str(ex)), 400

    @app.errorhandler(404)
    def generic_404(_):
        return jsonify(message="Resource not found."), 404

    @app.errorhandler(405)
    def generic_405(_):
        return jsonify(message="Method not allowed."), 405

    @app.errorhandler(Exception)
    def generic_500(ex):
        from werkzeug.exceptions import HTTPException
        if isinstance(ex, HTTPException):
            return jsonify(message=ex.description), ex.code
        app.logger.exception(ex)
        return jsonify(message="Unexpected server error."), 500
