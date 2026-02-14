import { Injectable } from '@angular/core';
import { HttprequestService } from './http.service';
import { Observable } from 'rxjs';

interface TokenResponse {
  access_token: string;
  token_type: string;
}

@Injectable({ providedIn: 'root' })
export class AuthService {
  constructor(private http: HttprequestService) {}

  login(email: string, password: string): Observable<TokenResponse> {
    return this.http.post('login', { email, password }) as Observable<TokenResponse>;
  }

  googleLogin(token: string): Observable<TokenResponse> {
    return this.http.post('auth/google', { token }) as Observable<TokenResponse>;
  }

  saveToken(token: string) {
    localStorage.setItem('token', token);
  }

  isLoggedIn(): boolean {
    return !!localStorage.getItem('token');
  }

  logout() {
    localStorage.removeItem('token');
  }
}
