<!-- Source: PHP Documentation, php/doc-en, reference/gmagick/gmagick/profileimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Gmagick::profileimage

Adds or removes a profile from an image

# Description

    Gmagick Gmagick::profileimage(string $name, string $profile)

Adds or removes a ICC, IPTC, or generic profile from an image. If the profile is `null`, it is removed from the image otherwise added. Use a name of `*` and a profile of `null` to remove all profiles from the image.

# Parameters

`name`  
Name of profile to add or remove: ICC, IPTC, or generic profile.

`profile`  
The profile.

# Return Values

The `Gmagick` object.

# Errors/Exceptions
