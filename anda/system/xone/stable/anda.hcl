project pkg {
               arches = ["x86_64"]
	rpm {
		spec = "xone-kmod.spec"
	}
	labels {
		mock = 1
	}
}
