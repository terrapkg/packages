let tags = gh_tags("StardustXR/solar-sailer");
tags.reverse();
for tag in tags {
    if !tag.contains("-") {
        rpm.version(tag);
        break;
    }
}
