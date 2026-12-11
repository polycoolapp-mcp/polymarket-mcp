# Privacy

This plugin sends the parameters of each tool call (for example a category, a period, or a trader name or wallet address) to the public Polycool API at https://polycoolapp.com/api/v1 and returns the answer to Dify. It needs no account and no API key.

The plugin itself collects, stores and logs nothing. On the server side, Polycool receives the request parameters, the caller's IP address and the client name, uses the IP address for rate limiting and keeps aggregate usage counts. It does not receive the content of your conversations. Full policy: https://polycoolapp.com/privacy

Contact: ana@polycoolapp.com
