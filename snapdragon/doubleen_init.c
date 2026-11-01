/* Doubleen OS boot program (PID 1).
   Looks for the USB stick's  \doubleen\doubleen_os  and runs it; if it's not
   there, runs the copy built into the image. So updating Doubleen is just
   copying a new doubleen_os file onto the stick.
   Enter = run again, q = power off. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dirent.h>
#include <unistd.h>
#include <sys/mount.h>
#include <sys/stat.h>
#include <sys/wait.h>
#include <sys/reboot.h>

#define STICK   "/stick"
#define PYAPP   STICK "/doubleen/doubleen.py"
#define UPDATED STICK "/doubleen/doubleen_os"
#define BUILTIN "/bin/doubleen_os"
#define PYTHON  "/opt/python/bin/python3"

/* Try every disk partition; keep the first FAT one that has a doubleen folder. */
static int find_stick(void) {
    char dev[300];
    struct stat st;
    DIR *d = opendir("/sys/class/block");
    if (!d) return 0;
    struct dirent *e;
    while ((e = readdir(d))) {
        if (e->d_name[0] == '.' || strncmp(e->d_name, "loop", 4) == 0 ||
            strncmp(e->d_name, "ram", 3) == 0) continue;
        snprintf(dev, sizeof dev, "/dev/%s", e->d_name);
        if (mount(dev, STICK, "vfat", 0, "utf8") != 0) continue;
        if (stat(STICK "/doubleen", &st) == 0 && S_ISDIR(st.st_mode)) {
            closedir(d);
            return 1;
        }
        umount(STICK);
    }
    closedir(d);
    return 0;
}

int main(void) {
    mkdir("/proc", 0755); mkdir("/sys", 0755); mkdir("/dev", 0755); mkdir(STICK, 0755);
    mount("proc", "/proc", "proc", 0, NULL);
    mount("sysfs", "/sys", "sysfs", 0, NULL);
    mount("devtmpfs", "/dev", "devtmpfs", 0, NULL);

    /* USB devices take a few seconds to appear after boot */
    int found = 0;
    for (int i = 0; i < 10 && !found; i++) {
        found = find_stick();
        if (!found) sleep(1);
    }

    /* Environment for programs (Python needs these) */
    setenv("PATH", "/opt/python/bin:/bin", 1);
    setenv("HOME", "/root", 1);
    setenv("TERM", "linux", 1);
    setenv("LANG", "C.UTF-8", 1);
    setenv("PYTHONIOENCODING", "utf-8", 1);
    setenv("PYTHONDONTWRITEBYTECODE", "1", 1);
    mkdir("/root", 0755);

    /* Files saved by apps in /data live on the stick, so they survive reboots */
    if (found) {
        mkdir(STICK "/doubleen/data", 0755);
        symlink(STICK "/doubleen/data", "/data");
        chdir(STICK "/doubleen");
    } else {
        mkdir("/data", 0755);
    }

    /* Pick what to run: doubleen.py > doubleen_os on the stick > built-in */
    const char *prog = BUILTIN;
    int python = 0;
    struct stat st;
    if (found && stat(PYAPP, &st) == 0 && stat(PYTHON, &st) == 0) {
        python = 1;
        printf("Doubleen: running doubleen.py from the USB stick\n");
    } else if (found && stat(UPDATED, &st) == 0) {
        prog = UPDATED;
        printf("Doubleen: running updated version from the USB stick\n");
    } else {
        printf("Doubleen: running built-in version\n");
    }

    for (;;) {
        pid_t pid = fork();
        if (pid == 0) {
            if (python) {
                execl(PYTHON, "python3", PYAPP, (char *)NULL);
                perror("Could not start Python");
            }
            char *argv[] = {(char *)prog, NULL};
            execv(prog, argv);
            perror("Could not start the updated version, using built-in");
            execv(BUILTIN, (char *[]){BUILTIN, NULL});
            _exit(1);
        }
        waitpid(pid, NULL, 0);
        printf("\nPress Enter to run again, or type q then Enter to power off: ");
        fflush(stdout);
        int c = getchar();
        if (c == 'q' || c == 'Q') { sync(); reboot(RB_POWER_OFF); }
        while (c != '\n' && c != EOF) c = getchar();
    }
}
