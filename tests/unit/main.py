import os
import logging
from auth_gateway.config import Config
from auth_gateway.app import create_app

if __name__ == '__main__':
    config = Config(os.environ.get('AUTH_GATEWAY_ENV') or 'development')
    app = create_app(config)

    if config.DEBUG:
        logging.basicConfig(level=logging.DEBUG)
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        app.run(host='0.0.0.0', port=5000)