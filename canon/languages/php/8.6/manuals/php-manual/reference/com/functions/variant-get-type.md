<!-- Source: PHP Documentation, php/doc-en, reference/com/functions/variant-get-type.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

variant_get_type

Returns the type of a variant object

# Description

    int variant_get_type(variant $variant)

Returns the type of a variant object.

# Parameters

`variant`  
The variant object.

# Return Values

This function returns an integer value that indicates the type of `variant`, which can be an instance of [???](#class.com), [???](#class.dotnet) or [???](#class.variant) classes. The return value can be compared to one of the `VT_*` constants.

The return value for COM and DOTNET objects will usually be `VT_DISPATCH`; the only reason this function works for those classes is because COM and DOTNET are descendants of VARIANT.

# See Also

`variant_set_type`
