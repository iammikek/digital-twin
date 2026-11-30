<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/stmt-init.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::stmt_init

mysqli_stmt_init

Initializes a statement and returns an object for use with mysqli_stmt_prepare

# Description

    mysqli_stmt mysqli::stmt_init()

    mysqli_stmt mysqli_stmt_init(mysqli $mysql)

Allocates and initializes a statement object suitable for `mysqli_stmt_prepare`.

> [!NOTE]
> Any subsequent call to any `mysqli_stmt` method will fail until `mysqli_stmt_prepare` is called.

# Parameters

# Return Values

Returns a `mysqli_stmt` object.

# See Also

`mysqli_stmt_prepare`
