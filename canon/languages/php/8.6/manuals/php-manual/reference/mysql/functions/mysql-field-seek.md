<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-field-seek.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_field_seek

Set result pointer to a specified field offset

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_field_seek
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDOStatement::fetch
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> using the
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> cursor_orientation
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> and
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> offset
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> parameters
>
> </div>

# Description

    bool mysql_field_seek(resource $result, int $field_offset)

Seeks to the specified field offset. If the next call to `mysql_fetch_field` doesn't include a field offset, the field offset specified in `mysql_field_seek` will be returned.

# Parameters

# Return Values

# See Also

mysql_fetch_field
