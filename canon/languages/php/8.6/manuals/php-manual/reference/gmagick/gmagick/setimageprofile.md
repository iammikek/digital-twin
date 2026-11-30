<!-- Source: PHP Documentation, php/doc-en, reference/gmagick/gmagick/setimageprofile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Gmagick::setimageprofile

Adds a named profile to the Gmagick object

# Description

    Gmagick Gmagick::setimageprofile(string $name, string $profile)

Adds a named profile to the Gmagick object. If a profile with the same name already exists, it is replaced. This method differs from the Gmagick::profileimage() method in that it does not apply any CMS color profiles.

# Parameters

`name`  
Name of profile to add or remove: ICC, IPTC, or generic profile.

`profile`  
The profile.

# Return Values

The Gmagick object on success.

# Errors/Exceptions
