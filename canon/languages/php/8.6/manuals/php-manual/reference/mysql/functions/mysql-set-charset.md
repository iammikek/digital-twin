<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-set-charset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_set_charset

Sets the client character set

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_set_charset
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDO: Add
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> charset
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> to the connection string, such as
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> charset=utf8
>
> </div>

# Description

    bool mysql_set_charset(string $charset, [resource $link_identifier = NULL])

Sets the default character set for the current connection.

# Parameters

`charset`  
A valid character set name.

# Return Values

# Notes

> [!NOTE]
> This function requires MySQL 5.0.7 or later.

> [!NOTE]
> This is the preferred way to change the charset. Using `mysql_query` to set it (such as `SET NAMES utf8`) is not recommended. See the [MySQL character set concepts](#mysqlinfo.concepts.charset) section for more information.

# See Also

Setting character sets in MySQL

List of character sets that MySQL supports

mysql_client_encoding
