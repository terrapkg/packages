let tags = gh_tags("StardustXR/armillary");
tags.reverse();
for tag in tags {
    if !tag.contains("-") {
        rpm.version(tag);
        break;
    }
}
