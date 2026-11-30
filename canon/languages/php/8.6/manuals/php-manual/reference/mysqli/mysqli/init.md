<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/init.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::init

mysqli_init

Initializes MySQLi and returns an object for use with mysqli_real_connect()

# Description

    bool mysqli::init()

    mysqli mysqli_init()

Allocates or initializes a MYSQL object suitable for `mysqli_options` and `mysqli_real_connect`.

> [!NOTE]
> Any subsequent call to any mysqli function (except `mysqli_options` and `mysqli_ssl_set`) will fail until `mysqli_real_connect` is called.

# Parameters

# Return Values

mysqli::init returns `null` on success, . `mysqli_init` returns an object on success, .

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | The object-oriented style mysqli::init method has been deprecated. Replace calls to parent::init with parent::\_\_construct. |

# Examples

See `mysqli_real_connect`.

# See Also

`mysqli_options`, `mysqli_close`, `mysqli_real_connect`, `mysqli_connect`
