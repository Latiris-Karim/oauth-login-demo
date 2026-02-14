import { Component, OnInit } from '@angular/core';
import { AuthService } from '../services/auth.service';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';

declare const google: any;

@Component({
  standalone: true,
  selector: 'app-login',
  imports: [FormsModule],
  templateUrl:'./login.html'
})
export class LoginComponent implements OnInit {
  email = '';
  password = '';

  constructor(private auth: AuthService, private router: Router) {}

  ngOnInit() {
    google.accounts.id.initialize({
      client_id: '634890882945-560pgflkol4pnq2rj9aj3lptlpgi00hr.apps.googleusercontent.com',
      callback: (res: any) => {
      this.auth.googleLogin(res.credential)
        .subscribe(r => {
      this.auth.saveToken(r.access_token);
      this.router.navigate(['/quotes']);
    });
}
    });

    google.accounts.id.renderButton(
      document.getElementById('google-btn'),
      { theme: 'outline', size: 'large' }
    );
  }

  login() {
  this.auth.login(this.email, this.password)
    .subscribe(r => {
      this.auth.saveToken(r.access_token);
      this.router.navigate(['/quotes']);
    });
}
logout() {
  this.auth.logout();
  this.router.navigate(['/login']);
}


}
